{{ config(
    materialized='table'
) }}

{{ build_core_latest_model(ref('int_products'), 'PRODUCT_ID') }}