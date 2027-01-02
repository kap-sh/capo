"""Generated from Smithy shape ``com.amazonaws.migrationhub#ApplicationState``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_migration_hub.types.application_id
    import capo_migration_hub.types.application_status
    import capo_migration_hub.types.update_date_time


class ApplicationState(TypedDict, closed=True):
    application_id: NotRequired["capo_migration_hub.types.application_id.ApplicationId"]
    """<p>The configurationId from the Application Discovery Service that uniquely identifies an application.</p>"""
    application_status: NotRequired[
        "capo_migration_hub.types.application_status.ApplicationStatus"
    ]
    """<p>The current status of an application.</p>"""
    last_updated_time: NotRequired[
        "capo_migration_hub.types.update_date_time.UpdateDateTime"
    ]
    """<p>The timestamp when the application status was last updated.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ApplicationState:
    out: ApplicationState = {}  # type: ignore[typeddict-item]
    if data.get("ApplicationId") is not None:
        out["application_id"] = data["ApplicationId"]
    if data.get("ApplicationStatus") is not None:
        import capo_migration_hub.types.application_status

        out["application_status"] = (
            capo_migration_hub.types.application_status._deserialize_aws_json_1_1(
                data["ApplicationStatus"]
            )
        )
    if data.get("LastUpdatedTime") is not None:
        import capo_migration_hub.types.update_date_time

        out["last_updated_time"] = (
            capo_migration_hub.types.update_date_time._deserialize_aws_json_1_1(
                data["LastUpdatedTime"]
            )
        )
    return out
