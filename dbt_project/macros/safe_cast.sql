{% macro safe_cast(column, datatype) %}

TRY_CAST({{ column }} AS {{ datatype }})

{% endmacro %}