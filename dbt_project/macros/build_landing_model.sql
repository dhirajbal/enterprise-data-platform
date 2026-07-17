{% macro build_landing_model(schema, table) %}

SELECT 
    *
FROM {{ source(schema, table) }}

{% endmacro %}