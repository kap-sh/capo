"""Generated from Smithy shape ``com.amazonaws.launchwizard#DeleteDeploymentInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_launch_wizard.types.deployment_id


class DeleteDeploymentInput(TypedDict, closed=True):
    deployment_id: "capo_launch_wizard.types.deployment_id.DeploymentId"
    """<p>The ID of the deployment.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteDeploymentInput) -> dict:
    out: dict = {}
    out["deploymentId"] = value["deployment_id"]
    return out
