SELECT

    fo.ORDER_ID,

    fo.ORDER_DATE,

    dc.CUSTOMER_ID,
    dc.FIRST_NAME,
    dc.LAST_NAME,

    dp.PRODUCT_NAME,
    dp.CATEGORY,

    ds.STORE_NAME,
    ds.CITY,
    ds.STATE,

    foi.QUANTITY,

    foi.UNIT_PRICE,

    foi.TOTAL_AMOUNT

FROM {{ ref('fact_order_items') }} foi

JOIN {{ ref('fact_orders') }} fo

ON foi.ORDER_ID = fo.ORDER_ID

JOIN {{ ref('dim_customers') }} dc

ON fo.CUSTOMER_SK = dc.CUSTOMER_SK

JOIN {{ ref('dim_products') }} dp

ON foi.PRODUCT_SK = dp.PRODUCT_SK

JOIN {{ ref('dim_stores') }} ds

ON fo.STORE_SK = ds.STORE_SK