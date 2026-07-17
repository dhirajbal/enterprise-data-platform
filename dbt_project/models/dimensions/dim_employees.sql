SELECT

    {{ dimension_surrogate_key([
        'EMPLOYEE_ID',
        'DBT_VALID_FROM'
    ]) }} AS EMPLOYEE_SK,

    EMPLOYEE_ID,

    FIRST_NAME,

    LAST_NAME,

    EMAIL,

    PHONE,

    DEPARTMENT,

    SALARY,

    HIRE_DATE,

    IS_ACTIVE,

    {{ dimension_audit_columns() }},

    {{ dimension_metadata_columns() }},

    {{ current_dimension_flag() }} AS IS_CURRENT

FROM {{ ref('employees_snapshot') }}