WITH source AS (

    SELECT *

    FROM {{ ref('ld_orders') }}

),

renamed AS (

    SELECT

        {{ safe_cast('ORDER_ID','NUMBER') }} AS ORDER_ID,

        {{ safe_cast('CUSTOMER_ID','NUMBER') }} AS CUSTOMER_ID,

        {{ safe_cast('STORE_ID','NUMBER') }} AS STORE_ID,

        TRY_TO_TIMESTAMP_NTZ(ORDER_DATE) AS ORDER_DATE,

        TOTAL_AMOUNT,

        {{ standardize_text('STATUS') }} AS STATUS,

        SOURCE_FILE,

        LOAD_TIMESTAMP,

        {{ audit_columns() }}

    FROM source

)

SELECT *

FROM renamed