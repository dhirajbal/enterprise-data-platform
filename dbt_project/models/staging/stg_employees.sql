WITH source AS (

    SELECT *

    FROM {{ ref('ld_employees') }}

),

renamed AS (

    SELECT

        {{ safe_cast('EMPLOYEE_ID', 'NUMBER') }} AS EMPLOYEE_ID,

        {{ standardize_text('FIRST_NAME') }} AS FIRST_NAME,

        {{ standardize_text('LAST_NAME') }} AS LAST_NAME,

        {{ null_if_blank('EMAIL') }} AS EMAIL,

        {{ null_if_blank('PHONE') }} AS PHONE,

        {{ standardize_text('DEPARTMENT') }} AS DEPARTMENT,

        SALARY,

        TRY_TO_TIMESTAMP_NTZ(HIRE_DATE) AS HIRE_DATE,

        IS_ACTIVE,

        SOURCE_FILE,

        LOAD_TIMESTAMP,

        {{ audit_columns() }}

    FROM source

)

SELECT *

FROM renamed