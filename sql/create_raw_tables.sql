-- ============================================================================
-- STRATEX ANALYTICS - SUPPLY CHAIN VELOCITY ENGINE ARCHITECTURE
-- ============================================================================

-- 1. DEFINE ADMINISTRATIVE ENVIRONMENT & COST-SAFE WAREHOUSE
CREATE OR REPLACE DATABASE STRATEX_SCM_DB;
CREATE OR REPLACE SCHEMA STRATEX_SCM_DB.RAW;

CREATE OR REPLACE WAREHOUSE STRATEX_SCM_WH WITH
    WAREHOUSE_SIZE = 'XSMALL'            -- Minimizes credit consumption
    AUTO_SUSPEND = 60                    -- Shuts down after 1 minute of inactivity
    AUTO_RESUME = TRUE
    COMMENT = 'Cost-managed compute warehouse for Stratex SCM pipeline';

USE WAREHOUSE STRATEX_SCM_WH;
USE DATABASE STRATEX_SCM_DB;
USE SCHEMA RAW;

-- 2. CREATE RAW INGESTION SCHEMA FOR SUPPLIER SHIPMENTS
CREATE OR REPLACE TABLE STRATEX_SCM_DB.RAW.SRC_SUPPLIER_SHIPMENTS (
    order_id                 VARCHAR(50),
    product_id               VARCHAR(50),
    product_name             VARCHAR(100),
    category                 VARCHAR(100),
    supplier_id              VARCHAR(50),
    supplier_name            VARCHAR(150),
    warehouse_id             VARCHAR(50),
    order_date               TIMESTAMP_NTZ, -- Keeps timezones clean
    expected_delivery_date   DATE,
    actual_delivery_date     DATE,
    quantity_ordered         INT,
    quantity_received        INT,
    unit_cost_usd            NUMBER(10, 2)  -- Exact decimal precision for financial metrics
);

-- 3. CREATE RAW INGESTION SCHEMA FOR DAILY WAREHOUSE INVENTORY
CREATE OR REPLACE TABLE STRATEX_SCM_DB.RAW.SRC_WAREHOUSE_INVENTORY (
    snapshot_date            DATE,
    warehouse_id             VARCHAR(50),
    warehouse_location       VARCHAR(100),
    product_id               VARCHAR(50),
    current_stock_level      INT,
    max_capacity             INT,
    daily_demand_units       INT,
    safety_stock_threshold   INT
);

-- 4. VERIFY TRANSLATION WORKSPACE
SHOW TABLES IN SCHEMA STRATEX_SCM_DB.RAW;
