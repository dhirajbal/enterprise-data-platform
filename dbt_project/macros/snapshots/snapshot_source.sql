{% macro snapshot_source(model_name, where_clause=None) %}

SELECT *

FROM {{ ref(model_name) }}

{% if where_clause %}
WHERE {{ where_clause }}
{% endif %}

{% endmacro %}