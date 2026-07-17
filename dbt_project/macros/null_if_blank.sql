{% macro null_if_blank(column) %}

NULLIF(TRIM({{ column }}), '')

{% endmacro %}