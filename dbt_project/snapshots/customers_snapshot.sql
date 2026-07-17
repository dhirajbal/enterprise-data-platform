{% snapshot customers_snapshot %}

{{ snapshot_config(

    unique_key='CUSTOMER_ID',

    check_cols=[

        'FIRST_NAME',
        'LAST_NAME',
        'EMAIL',
        'CITY',
        'STATE',
        'COUNTRY',
        'IS_ACTIVE'

    ]

) }}

{{ snapshot_source('int_customers_latest') }}

{% endsnapshot %}