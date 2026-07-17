SELECT

    ORDER_ID,

    dc.CUSTOMER_SK,

    ds.STORE_SK,

    ORDER_DATE,

    TOTAL_AMOUNT,

    STATUS,

    o.LOAD_TIMESTAMP

FROM {{ ref('int_orders') }} o

LEFT JOIN {{ ref('dim_customers') }} dc
ON o.CUSTOMER_ID = dc.CUSTOMER_ID
AND dc.IS_CURRENT = TRUE

LEFT JOIN {{ ref('dim_stores') }} ds
ON o.STORE_ID = ds.STORE_ID