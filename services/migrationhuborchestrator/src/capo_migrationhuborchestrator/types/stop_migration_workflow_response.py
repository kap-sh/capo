"""Generated from Smithy shape ``com.amazonaws.migrationhuborchestrator#StopMigrationWorkflowResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_migrationhuborchestrator.types.migration_workflow_id
    import capo_migrationhuborchestrator.types.migration_workflow_status_enum


class StopMigrationWorkflowResponse(TypedDict, closed=True):
    id: NotRequired[
        "capo_migrationhuborchestrator.types.migration_workflow_id.MigrationWorkflowId"
    ]
    """<p>The ID of the migration workflow.</p>"""
    arn: NotRequired["str"]
    """<p>The Amazon Resource Name (ARN) of the migration workflow.</p>"""
    status: NotRequired[
        "capo_migrationhuborchestrator.types.migration_workflow_status_enum.MigrationWorkflowStatusEnum"
    ]
    """<p>The status of the migration workflow.</p>"""
    status_message: NotRequired["str"]
    """<p>The status message of the migration workflow.</p>"""
    last_stop_time: NotRequired["datetime.datetime"]
    """<p>The time at which the migration workflow was stopped.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StopMigrationWorkflowResponse:
    out: StopMigrationWorkflowResponse = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("status") is not None:
        out["status"] = data["status"]
    if data.get("statusMessage") is not None:
        out["status_message"] = data["statusMessage"]
    if data.get("lastStopTime") is not None:
        import capo_migrationhuborchestrator.types._prelude.timestamp

        out["last_stop_time"] = (
            capo_migrationhuborchestrator.types._prelude.timestamp._deserialize_json(
                data["lastStopTime"]
            )
        )
    return out
