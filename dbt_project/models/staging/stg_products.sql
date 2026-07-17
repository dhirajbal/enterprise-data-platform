WITH source AS (

    SELECT *

    FROM {{ ref('ld_products') }}

),

renamed AS (

    SELECT

        {{ safe_cast('PRODUCT_ID','NUMBER') }} AS PRODUCT_ID,

        {{ standardize_text('PRODUCT_NAME') }} AS PRODUCT_NAME,

        {{ standardize_text('CATEGORY') }} AS CATEGORY,

        PRICE,

        COST,

        TRY_TO_TIMESTAMP_NTZ(CREATED_AT) AS CREATED_AT,

        IS_ACTIVE,

        SOURCE_FILE,

        LOAD_TIMESTAMP,

        {{ audit_columns() }}

    FROM source

)

SELECT *

FROM renamed