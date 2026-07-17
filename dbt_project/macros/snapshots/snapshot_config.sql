{% macro snapshot_config(

    unique_key,
    check_cols,
    strategy='check',
    updated_at=None,
    target_schema='SNAPSHOTS',
    invalidate_hard_deletes=True

) %}

{{
    config(

        target_schema=target_schema,

        strategy=strategy,

        unique_key=unique_key,

        check_cols=check_cols if strategy == 'check' else none,

        updated_at=updated_at if strategy == 'timestamp' else none,

        invalidate_hard_deletes=invalidate_hard_deletes

    )
}}

{% endmacro %}