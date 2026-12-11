USE FPA_Finance;
GO

-- Dimension tables
CREATE TABLE dim_country (
    country_id   INT IDENTITY(1,1) PRIMARY KEY,
    country_name NVARCHAR(50) NOT NULL UNIQUE,
    is_real_data BIT NOT NULL DEFAULT 1
);

CREATE TABLE dim_product (
    product_id   INT IDENTITY(1,1) PRIMARY KEY,
    product_name NVARCHAR(50) NOT NULL UNIQUE
);

CREATE TABLE dim_segment (
    segment_id   INT IDENTITY(1,1) PRIMARY KEY,
    segment_name NVARCHAR(50) NOT NULL UNIQUE
);

-- Fact table
CREATE TABLE fact_sales (
    sales_id            INT IDENTITY(1,1) PRIMARY KEY,
    sale_date           DATE NOT NULL,
    sale_year           INT,
    month_number        INT,
    month_name          NVARCHAR(20),
    country_id          INT NOT NULL REFERENCES dim_country(country_id),
    product_id          INT NOT NULL REFERENCES dim_product(product_id),
    segment_id          INT NOT NULL REFERENCES dim_segment(segment_id),
    discount_band       NVARCHAR(20),
    units_sold          DECIMAL(18,2),
    manufacturing_price DECIMAL(18,2),
    sale_price          DECIMAL(18,2),
    gross_sales         DECIMAL(18,2),
    discounts           DECIMAL(18,2),
    sales               DECIMAL(18,2),
    cogs                DECIMAL(18,2),
    profit              DECIMAL(18,2),
    data_source         NVARCHAR(20) NOT NULL DEFAULT 'Imported'
);

-- Load dimensions
INSERT INTO dim_country (country_name, is_real_data)
SELECT DISTINCT LTRIM(RTRIM(Country)),
       CASE WHEN LTRIM(RTRIM(Country)) IN ('Germany','France') THEN 1 ELSE 0 END
FROM stg_sales;

INSERT INTO dim_product (product_name)
SELECT DISTINCT LTRIM(RTRIM(Product)) FROM stg_sales;

INSERT INTO dim_segment (segment_name)
SELECT DISTINCT LTRIM(RTRIM(Segment)) FROM stg_sales;

-- Load fact table
INSERT INTO fact_sales (
    sale_date, sale_year, month_number, month_name,
    country_id, product_id, segment_id, discount_band,
    units_sold, manufacturing_price, sale_price, gross_sales,
    discounts, sales, cogs, profit, data_source
)
SELECT
    TRY_CONVERT(DATE, s.[Date]),
    s.[Year],
    s.[Month_Number],
    LTRIM(RTRIM(s.[Month_Name])),
    c.country_id,
    p.product_id,
    g.segment_id,
    LTRIM(RTRIM(s.[Discount_Band])),
    ISNULL(TRY_CAST(s.[Units_Sold] AS DECIMAL(18,2)), 0),
    ISNULL(TRY_CAST(REPLACE(REPLACE(REPLACE(REPLACE(CAST(s.[Manufacturing_Price] AS NVARCHAR(50)),'$',''),',',''),'(','-'),')','') AS DECIMAL(18,2)), 0),
    ISNULL(TRY_CAST(REPLACE(REPLACE(REPLACE(REPLACE(CAST(s.[Sale_Price] AS NVARCHAR(50)),'$',''),',',''),'(','-'),')','') AS DECIMAL(18,2)), 0),
    ISNULL(TRY_CAST(REPLACE(REPLACE(REPLACE(REPLACE(CAST(s.[Gross_Sales] AS NVARCHAR(50)),'$',''),',',''),'(','-'),')','') AS DECIMAL(18,2)), 0),
    ISNULL(TRY_CAST(REPLACE(REPLACE(REPLACE(REPLACE(CAST(s.[Discounts] AS NVARCHAR(50)),'$',''),',',''),'(','-'),')','') AS DECIMAL(18,2)), 0),
    ISNULL(TRY_CAST(REPLACE(REPLACE(REPLACE(REPLACE(CAST(s.[Sales] AS NVARCHAR(50)),'$',''),',',''),'(','-'),')','') AS DECIMAL(18,2)), 0),
    ISNULL(TRY_CAST(REPLACE(REPLACE(REPLACE(REPLACE(CAST(s.[COGS] AS NVARCHAR(50)),'$',''),',',''),'(','-'),')','') AS DECIMAL(18,2)), 0),
    ISNULL(TRY_CAST(REPLACE(REPLACE(REPLACE(REPLACE(CAST(s.[Profit] AS NVARCHAR(50)),'$',''),',',''),'(','-'),')','') AS DECIMAL(18,2)), 0),
    'Imported'
FROM stg_sales s
JOIN dim_country c ON c.country_name = LTRIM(RTRIM(s.Country))
JOIN dim_product p ON p.product_name = LTRIM(RTRIM(s.Product))
JOIN dim_segment g ON g.segment_name = LTRIM(RTRIM(s.Segment));