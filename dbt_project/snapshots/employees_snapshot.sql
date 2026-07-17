{% snapshot employees_snapshot %}

{{ snapshot_config(

    unique_key='EMPLOYEE_ID',

    check_cols=[

        'FIRST_NAME',
        'LAST_NAME',
        'EMAIL',
        'PHONE',
        'DEPARTMENT',
        'SALARY',
        'HIRE_DATE',
        'IS_ACTIVE'

    ]

) }}

{{ snapshot_source('int_employees_latest') }}

{% endsnapshot %}