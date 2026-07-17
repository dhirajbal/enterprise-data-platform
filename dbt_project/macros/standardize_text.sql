{% macro standardize_text(column) %}

UPPER(
    TRIM({{ column }})
)

{% endmacro %}