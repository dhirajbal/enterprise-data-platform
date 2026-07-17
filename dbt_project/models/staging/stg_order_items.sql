WITH source AS (

    SELECT *

    FROM {{ ref('ld_order_items') }}

),

renamed AS (

    SELECT

        {{ safe_cast('ORDER_ITEM_ID','NUMBER') }} AS ORDER_ITEM_ID,

        {{ safe_cast('ORDER_ID','NUMBER') }} AS ORDER_ID,

        {{ safe_cast('PRODUCT_ID','NUMBER') }} AS PRODUCT_ID,

        {{ safe_cast('QUANTITY','NUMBER') }} AS QUANTITY,

        UNIT_PRICE,

        TOTAL_AMOUNT,

        SOURCE_FILE,

        LOAD_TIMESTAMP,

        {{ audit_columns() }}

    FROM source

)

SELECT *

FROM renamed