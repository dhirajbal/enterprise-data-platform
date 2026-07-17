SELECT *

FROM {{ ref('int_customers_latest') }}

WHERE CUSTOMER_STATUS

NOT IN (

'ACTIVE',

'INACTIVE'

)