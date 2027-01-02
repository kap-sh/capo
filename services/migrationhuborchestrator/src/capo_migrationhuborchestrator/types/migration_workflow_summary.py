"""Generated from Smithy shape ``com.amazonaws.migrationhuborchestrator#MigrationWorkflowSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_migrationhuborchestrator.types.migration_workflow_id
    import capo_migrationhuborchestrator.types.migration_workflow_status_enum


class MigrationWorkflowSummary(TypedDict, closed=True):
    id: NotRequired[
        "capo_migrationhuborchestrator.types.migration_workflow_id.MigrationWorkflowId"
    ]
    """<p>The ID of the migration workflow.</p>"""
    name: NotRequired["str"]
    """<p>The name of the migration workflow.</p>"""
    template_id: NotRequired["str"]
    """<p>The ID of the template.</p>"""
    ads_application_configuration_name: NotRequired["str"]
    """<p>The name of the application configured in Application Discovery Service.</p>"""
    status: NotRequired[
        "capo_migrationhuborchestrator.types.migration_workflow_status_enum.MigrationWorkflowStatusEnum"
    ]
    """<p>The status of the migration workflow.</p>"""
    creation_time: NotRequired["datetime.datetime"]
    """<p>The time at which the migration workflow was created.</p>"""
    end_time: NotRequired["datetime.datetime"]
    """<p>The time at which the migration workflow ended.</p>"""
    status_message: NotRequired["str"]
    """<p>The status message of the migration workflow.</p>"""
    completed_steps: NotRequired["int"]
    """<p>The steps completed in the migration workflow.</p>"""
    total_steps: NotRequired["int"]
    """<p>All the steps in a migration workflow.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MigrationWorkflowSummary:
    out: MigrationWorkflowSummary = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("templateId") is not None:
        out["template_id"] = data["templateId"]
    if data.get("adsApplicationConfigurationName") is not None:
        out["ads_application_configuration_name"] = data[
            "adsApplicationConfigurationName"
        ]
    if data.get("status") is not None:
        out["status"] = data["status"]
    if data.get("creationTime") is not None:
        import capo_migrationhuborchestrator.types._prelude.timestamp

        out["creation_time"] = (
            capo_migrationhuborchestrator.types._prelude.timestamp._deserialize_json(
                data["creationTime"]
            )
        )
    if data.get("endTime") is not None:
        import capo_migrationhuborchestrator.types._prelude.timestamp

        out["end_time"] = (
            capo_migrationhuborchestrator.types._prelude.timestamp._deserialize_json(
                data["endTime"]
            )
        )
    if data.get("statusMessage") is not None:
        out["status_message"] = data["statusMessage"]
    if data.get("completedSteps") is not None:
        out["completed_steps"] = data["completedSteps"]
    if data.get("totalSteps") is not None:
        out["total_steps"] = data["totalSteps"]
    return out
