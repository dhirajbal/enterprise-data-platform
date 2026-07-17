WITH duplicates AS (

    SELECT

        CUSTOMER_ID,

        COUNT(*) AS RECORD_COUNT

    FROM {{ ref('int_customers_latest') }}

    WHERE CUSTOMER_STATUS = 'ACTIVE'

    GROUP BY CUSTOMER_ID

    HAVING COUNT(*) > 1

)

SELECT *

FROM duplicates