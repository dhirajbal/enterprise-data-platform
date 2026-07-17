{% macro audit_columns() %}

CURRENT_TIMESTAMP() AS DBT_LOAD_TIMESTAMP

{% endmacro %}