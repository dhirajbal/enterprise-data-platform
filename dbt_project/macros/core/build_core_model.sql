{% macro build_core_model(source_model) %}

SELECT *

FROM {{ source_model }}

{% endmacro %}