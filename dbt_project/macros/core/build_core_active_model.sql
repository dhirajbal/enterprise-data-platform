{% macro build_core_active_model(source_model) %}

SELECT *

FROM {{ source_model }}

WHERE {{ is_active() }}

{% endmacro %}