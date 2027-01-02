"""Generated from Smithy shape ``com.amazonaws.launchwizard#DeploymentEventDataSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_launch_wizard.types.deployment_event_metadata
    import capo_launch_wizard.types.event_status


class DeploymentEventDataSummary(TypedDict, closed=True):
    name: NotRequired["str"]
    """<p>The name of the deployment event.</p>"""
    description: NotRequired["str"]
    """<p>The description of the deployment event.</p>"""
    status: NotRequired["capo_launch_wizard.types.event_status.EventStatus"]
    """<p>The status of the deployment event.</p>"""
    status_reason: NotRequired["str"]
    """<p>The reason of the deployment event status.</p>"""
    timestamp: NotRequired["datetime.datetime"]
    """<p>The timestamp of the deployment event.</p>"""
    metadata: NotRequired[
        "capo_launch_wizard.types.deployment_event_metadata.DeploymentEventMetadata"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeploymentEventDataSummary:
    out: DeploymentEventDataSummary = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("status") is not None:
        import capo_launch_wizard.types.event_status

        out["status"] = capo_launch_wizard.types.event_status._deserialize_json(
            data["status"]
        )
    if data.get("statusReason") is not None:
        out["status_reason"] = data["statusReason"]
    if data.get("timestamp") is not None:
        import capo_launch_wizard.types._prelude.timestamp

        out["timestamp"] = (
            capo_launch_wizard.types._prelude.timestamp._deserialize_json(
                data["timestamp"]
            )
        )
    if data.get("metadata") is not None:
        import capo_launch_wizard.types.deployment_event_metadata

        out["metadata"] = (
            capo_launch_wizard.types.deployment_event_metadata._deserialize_json(
                data["metadata"]
            )
        )
    return out
