{% macro build_core_latest_model(source_model, unique_key) %}

WITH source AS (

    SELECT *

    FROM {{ source_model }}

    {{ incremental_filter('LOAD_TIMESTAMP') }}

),

ranked AS (

    SELECT

        *,

        ROW_NUMBER() OVER(

            PARTITION BY {{ unique_key }}

            ORDER BY LOAD_TIMESTAMP DESC

        ) AS RN

    FROM source

)

SELECT *

FROM ranked

WHERE RN=1

{% endmacro %}
