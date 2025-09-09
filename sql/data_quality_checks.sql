/*  
    Quality Checks Script

    This script performs various quality checks for data consistency, accuracy, 
    and standardization across sales_transactions table. It includes checks for:
    - Null or duplicate primary keys.
    - Unwanted spaces in string fields.
    - Data standardization and consistency.
*/

-- Check for NULLs or Negative Values in Cost
-- Expectation: No Results
SELECT * FROM sales_transactions
WHERE quantity < 0 OR quantity IS NULL;

SELECT * FROM sales_transactions
WHERE price_per_unit < 0 OR price_per_unit IS NULL;

SELECT * FROM sales_transactions
WHERE total_price < 0 OR total_price IS NULL;

-- Check for NULLs or Duplicates in Primary Key
SELECT 
    customer_id,
    COUNT(*) 
FROM sales_transactions
GROUP BY  customer_id
HAVING COUNT(*) > 1 OR  customer_id IS NULL;

-- Check for Unwanted Spaces
-- Expectation: No Results
SELECT 
    product_name 
FROM sales_transactions
WHERE product_name != TRIM(product_name);

-- Check for Invalid Dates
-- Expectation: No Invalid Dates
SELECT 
	transaction_date
FROM sales_transactions
WHERE transaction_date > '2025-12-31' 
   OR transaction_date < '2025-01-01';
