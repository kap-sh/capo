"""Generated from Smithy shape ``com.amazonaws.amplifygen3#MigrationStep``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_amplifygen3.types.deployment_step_status
    import capo_amplifygen3.types.migration_name_list


class MigrationStep(TypedDict, closed=True):
    status: "capo_amplifygen3.types.deployment_step_status.DeploymentStepStatus"
    """<p>The status of the step.</p>"""
    started_at: NotRequired["datetime.datetime"]
    """<p>The time at which the step started.</p>"""
    ended_at: NotRequired["datetime.datetime"]
    """<p>The time at which the step ended.</p>"""
    applied_migration_names: NotRequired[
        "capo_amplifygen3.types.migration_name_list.MigrationNameList"
    ]
    """<p>The names of the migrations that the step applied.</p>"""
    skipped_migration_names: NotRequired[
        "capo_amplifygen3.types.migration_name_list.MigrationNameList"
    ]
    """<p>The names of the migrations that the step skipped.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MigrationStep:
    out: MigrationStep = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_amplifygen3.types.deployment_step_status

        out["status"] = capo_amplifygen3.types.deployment_step_status._deserialize_json(
            data["Status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_amplifygen3.types.deployment_step_status.DeploymentStepStatus", ""
        )
    if data.get("StartedAt") is not None:
        import capo_amplifygen3.types._prelude.timestamp

        out["started_at"] = capo_amplifygen3.types._prelude.timestamp._deserialize_json(
            data["StartedAt"]
        )
    if data.get("EndedAt") is not None:
        import capo_amplifygen3.types._prelude.timestamp

        out["ended_at"] = capo_amplifygen3.types._prelude.timestamp._deserialize_json(
            data["EndedAt"]
        )
    if data.get("AppliedMigrationNames") is not None:
        import capo_amplifygen3.types.migration_name_list

        out["applied_migration_names"] = (
            capo_amplifygen3.types.migration_name_list._deserialize_json(
                data["AppliedMigrationNames"]
            )
        )
    if data.get("SkippedMigrationNames") is not None:
        import capo_amplifygen3.types.migration_name_list

        out["skipped_migration_names"] = (
            capo_amplifygen3.types.migration_name_list._deserialize_json(
                data["SkippedMigrationNames"]
            )
        )
    return out
