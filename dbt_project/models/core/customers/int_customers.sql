WITH customers AS (

    SELECT *

    FROM {{ ref('stg_customers') }}

)

SELECT
    CUSTOMER_ID,
    FIRST_NAME,
    LAST_NAME,
    EMAIL,
    CITY,
    STATE,
    COUNTRY,
    CREATED_AT,
    IS_ACTIVE,
    RECORD_TYPE,
    SOURCE_FILE,
    LOAD_TIMESTAMP,
    DBT_LOAD_TIMESTAMP,
FROM customers