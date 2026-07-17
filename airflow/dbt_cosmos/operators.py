from cosmos.operators import (
    DbtDepsOperator,
    DbtRunOperator,
    DbtSnapshotOperator,
    DbtTestOperator,
)

from dbt_cosmos.project import PROJECT_CONFIG, PROJECT_DIR
from dbt_cosmos.profile import PROFILE_CONFIG
from dbt_cosmos.execution import EXECUTION_CONFIG


# def create_dbt_deps_task():

#     return DbtDepsOperator(
#         task_id="dbt_deps",
#         project_config=PROJECT_CONFIG,
#         profile_config=PROFILE_CONFIG,
#         execution_config=EXECUTION_CONFIG,
#     )


def create_dbt_run_task(
    task_id: str,
    select: str,
):

    return DbtRunOperator(
        task_id=task_id,
        project_dir=PROJECT_DIR,
        profile_config=PROFILE_CONFIG,
        execution_config=EXECUTION_CONFIG,
        install_deps=False,
        select=[select],
    )


# def create_dbt_run_task(task_id="dbt_run", **kwargs):
#     return DbtRunOperator(
#         task_id=task_id,
#         project_dir=PROJECT_DIR,
#         profile_config=PROFILE_CONFIG,
#         execution_config=EXECUTION_CONFIG,
#         install_deps=False,
#         **kwargs,
#     )


def create_snapshot_task():

    return DbtSnapshotOperator(
        task_id="dbt_snapshot",
        project_dir=PROJECT_DIR,
        profile_config=PROFILE_CONFIG,
        execution_config=EXECUTION_CONFIG,
        install_deps=False,
    )


def create_test_task():

    return DbtTestOperator(
        task_id="dbt_test",
        project_dir=PROJECT_DIR,
        profile_config=PROFILE_CONFIG,
        execution_config=EXECUTION_CONFIG,
        install_deps=False,
    )
