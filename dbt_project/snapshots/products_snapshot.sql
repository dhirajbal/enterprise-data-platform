{% snapshot products_snapshot %}

{{ snapshot_config(

    unique_key='PRODUCT_ID',

    check_cols=[

        'PRODUCT_NAME',
        'CATEGORY',
        'PRICE',
        'COST',
        'IS_ACTIVE'

    ]

) }}

{{ snapshot_source('int_products_latest') }}

{% endsnapshot %}