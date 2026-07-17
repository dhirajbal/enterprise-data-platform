SELECT

    ORDER_ITEM_ID,

    fo.ORDER_ID,

    dp.PRODUCT_SK,

    oi.QUANTITY,

    oi.UNIT_PRICE,

    oi.TOTAL_AMOUNT,

    oi.LOAD_TIMESTAMP

FROM {{ ref('int_order_items') }} oi

LEFT JOIN {{ ref('fact_orders') }} fo
ON oi.ORDER_ID = fo.ORDER_ID

LEFT JOIN {{ ref('dim_products') }} dp
ON oi.PRODUCT_ID = dp.PRODUCT_ID
AND dp.IS_CURRENT = TRUE    