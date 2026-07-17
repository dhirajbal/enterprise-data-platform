{% test not_blank(model, column_name) %}

SELECT
    *
FROM {{ model }}
WHERE TRIM(COALESCE({{ column_name }}, '')) = ''

{% endtest %}