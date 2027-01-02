"""Generated from Smithy shape ``com.amazonaws.launchwizard#DeleteDeploymentOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_launch_wizard.types.deployment_status


class DeleteDeploymentOutput(TypedDict, closed=True):
    status: NotRequired["capo_launch_wizard.types.deployment_status.DeploymentStatus"]
    """<p>The status of the deployment.</p>"""
    status_reason: NotRequired["str"]
    """<p>The reason for the deployment status.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteDeploymentOutput:
    out: DeleteDeploymentOutput = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        import capo_launch_wizard.types.deployment_status

        out["status"] = capo_launch_wizard.types.deployment_status._deserialize_json(
            data["status"]
        )
    if data.get("statusReason") is not None:
        out["status_reason"] = data["statusReason"]
    return out
