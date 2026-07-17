from cosmos import LoadMode, RenderConfig

RENDER_CONFIG = RenderConfig(
    load_method=LoadMode.DBT_LS,
    dbt_deps=False,
)
