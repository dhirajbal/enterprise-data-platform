SELECT

    {{ dimension_surrogate_key([
        'PRODUCT_ID',
        'DBT_VALID_FROM'
    ]) }} AS PRODUCT_SK,

    PRODUCT_ID,

    PRODUCT_NAME,

    CATEGORY,

    PRICE,

    COST,

    IS_ACTIVE,

    {{ dimension_audit_columns() }},

    {{ dimension_metadata_columns() }},

    {{ current_dimension_flag() }} AS IS_CURRENT

FROM {{ ref('products_snapshot') }}