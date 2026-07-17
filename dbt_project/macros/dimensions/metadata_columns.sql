{% macro dimension_metadata_columns() %}

CURRENT_TIMESTAMP() AS DIM_CREATED_AT,

'DBT' AS RECORD_SOURCE,

'CUSTOMER_PIPELINE' AS PIPELINE_NAME

{% endmacro %}