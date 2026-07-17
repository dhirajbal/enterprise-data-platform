{% test recent_timestamp(model, column_name, days=30) %}

SELECT
    *
FROM {{ model }}

WHERE

{{ column_name }}

<

DATEADD(
DAY,
-{{ days }},
CURRENT_TIMESTAMP()
)

{% endtest %}