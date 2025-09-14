/*
===============================================================================
DDL Script: Create Sales Transactions Tables
===============================================================================
Script Purpose:
    This script creates table the  for the Sales Transactions data,
    dropping existing tables if they already exist.
	Run this script to re-define the DDL structure of Sales Transactions Table
===============================================================================
*/


DROP TABLE IF EXISTS sales_transactions;
CREATE TABLE sales_transactions (
	id SERIAL PRIMARY KEY,
	transaction_id VARCHAR(50) NOT NULL,
	customer_id VARCHAR(50) NOT NULL,
	product_id VARCHAR(50) NOT NULL,
	product_name VARCHAR(50),
	quantity  NUMERIC(10,2),
	price_per_unit  NUMERIC(10,2),
	total_price  NUMERIC(10,2),
	transaction_date DATE,
	needs_review BOOLEAN
);


