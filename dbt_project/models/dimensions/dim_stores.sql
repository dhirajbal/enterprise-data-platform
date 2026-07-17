SELECT

    {{ dimension_surrogate_key([
        'STORE_ID'
    ]) }} AS STORE_SK,

    STORE_ID,

    STORE_NAME,

    CITY,

    STATE,

    COUNTRY,

    MANAGER,

    PHONE,

    CREATED_AT,

    DBT_LOAD_TIMESTAMP

FROM {{ ref('int_stores') }}