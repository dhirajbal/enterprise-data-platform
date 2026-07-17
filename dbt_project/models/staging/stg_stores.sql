WITH source AS (

    SELECT *

    FROM {{ ref('ld_stores') }}

),

renamed AS (

    SELECT

        {{ safe_cast('STORE_ID','NUMBER') }} AS STORE_ID,

        {{ standardize_text('STORE_NAME') }} AS STORE_NAME,

        {{ standardize_text('CITY') }} AS CITY,

        {{ standardize_text('STATE') }} AS STATE,

        {{ standardize_text('COUNTRY') }} AS COUNTRY,

        {{ standardize_text('MANAGER') }} AS MANAGER,

        {{ null_if_blank('PHONE') }} AS PHONE,

        TRY_TO_TIMESTAMP_NTZ(CREATED_AT) AS CREATED_AT,

        SOURCE_FILE,

        LOAD_TIMESTAMP,

        {{ audit_columns() }}

    FROM source

)

SELECT *

FROM renamed