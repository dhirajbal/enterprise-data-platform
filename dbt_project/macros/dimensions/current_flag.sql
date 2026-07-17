{% macro current_dimension_flag() %}

CASE
    WHEN DBT_VALID_TO IS NULL THEN TRUE
    ELSE FALSE
END

{% endmacro %}