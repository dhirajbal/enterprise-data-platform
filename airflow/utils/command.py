from config.dbt import (
    DBT_BIN,
    DBT_PROJECT_DIR,
    DBT_PROFILES_DIR,
    DBT_TARGET,
)


def build_dbt_command(
    command: str,
    select: str | None = None,
    vars: dict | None = None,
    full_refresh: bool = False,
) -> list[str]:

    cmd = [
        DBT_BIN,
        command,
        "--project-dir",
        str(DBT_PROJECT_DIR),
        "--profiles-dir",
        str(DBT_PROFILES_DIR),
        "--target",
        DBT_TARGET,
    ]

    if select:
        cmd.extend(["--select", select])

    if vars:
        import json

        cmd.extend(["--vars", json.dumps(vars)])

    if full_refresh:
        cmd.append("--full-refresh")

    return cmd
