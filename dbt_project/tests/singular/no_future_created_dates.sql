SELECT *

FROM {{ ref('int_customers_latest') }}

WHERE CREATED_AT::DATE

>

CURRENT_DATE