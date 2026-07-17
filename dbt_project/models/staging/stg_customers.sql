WITH source AS (

    SELECT *

    FROM {{  ref('ld_customers') }}

),

renamed AS (

    SELECT

        {{ safe_cast('CUSTOMER_ID', 'NUMBER') }} AS CUSTOMER_ID,

        {{ standardize_text('FIRST_NAME') }} AS FIRST_NAME,

        {{ standardize_text('LAST_NAME') }} AS LAST_NAME,

        {{ null_if_blank('EMAIL') }} AS EMAIL,

        {{ standardize_text('CITY') }} AS CITY,

        {{ standardize_text('STATE') }} AS STATE,

        {{ standardize_text('COUNTRY') }} AS COUNTRY,

       TRY_TO_TIMESTAMP_NTZ(CREATED_AT) AS CREATED_AT,

        IS_ACTIVE,

        RECORD_TYPE,

        SOURCE_FILE,

        LOAD_TIMESTAMP,

        {{ audit_columns() }}

    FROM source

)

SELECT *

FROM renamed