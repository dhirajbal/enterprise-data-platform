{% macro customer_full_name(first_name, last_name) %}

CONCAT(

    COALESCE({{ first_name }}, ''),

    ' ',

    COALESCE({{ last_name }}, '')

)

{% endmacro %}