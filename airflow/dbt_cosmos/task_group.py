from cosmos import DbtTaskGroup
from cosmos import RenderConfig
from cosmos.constants import LoadMode

from dbt_cosmos.project import PROJECT_CONFIG
from dbt_cosmos.profile import PROFILE_CONFIG
from dbt_cosmos.execution import EXECUTION_CONFIG
from dbt_cosmos.render import RENDER_CONFIG


DEFAULT_OPERATOR_ARGS = {
    "install_deps": False,
    "emit_datasets": False,
}


def create_dbt_task_group(
    *,
    group_id: str,
    select: list[str] | None = None,
    exclude: list[str] | None = None,
    render_config: RenderConfig | None = None,
    operator_args: dict | None = None,
):

    merged_operator_args = {
        **DEFAULT_OPERATOR_ARGS,
        **(operator_args or {}),
    }

    # If caller provides a complete RenderConfig, use it.
    # Otherwise use the default one.
    final_render_config = render_config or RENDER_CONFIG

    # If select/exclude is supplied, override the default RenderConfig.
    if select is not None or exclude is not None:
        final_render_config = RenderConfig(
            load_method=LoadMode.DBT_LS,
            select=select,
            exclude=exclude,
        )

    return DbtTaskGroup(
        group_id=group_id,
        project_config=PROJECT_CONFIG,
        profile_config=PROFILE_CONFIG,
        execution_config=EXECUTION_CONFIG,
        render_config=final_render_config,
        operator_args=merged_operator_args,
    )
