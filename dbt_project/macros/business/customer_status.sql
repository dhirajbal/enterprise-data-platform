{% macro customer_status() %}

CASE

    WHEN IS_ACTIVE THEN 'ACTIVE'

    ELSE 'INACTIVE'

END

{% endmacro %}