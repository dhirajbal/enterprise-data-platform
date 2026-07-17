{% macro dimension_audit_columns() %}

DBT_VALID_FROM,

DBT_VALID_TO,

DBT_UPDATED_AT,

CURRENT_TIMESTAMP() AS DIM_LOAD_TIMESTAMP

{% endmacro %}