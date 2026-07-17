SELECT

    {{ dimension_surrogate_key([
        'CUSTOMER_ID',
        'DBT_VALID_FROM'
    ]) }} AS CUSTOMER_SK,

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

    {{ dimension_audit_columns() }},

    {{ dimension_metadata_columns() }},

    {{ current_dimension_flag() }} AS IS_CURRENT

FROM {{ ref('customers_snapshot') }}