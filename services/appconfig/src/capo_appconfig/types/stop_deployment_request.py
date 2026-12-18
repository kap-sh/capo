"""Generated from Smithy shape ``com.amazonaws.appconfig#StopDeploymentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appconfig.types.boolean
    import capo_appconfig.types.integer
    import capo_appconfig.types.name


class StopDeploymentRequest(TypedDict, closed=True):
    application_id: "capo_appconfig.types.name.Name"
    """<p>The application ID.</p>"""
    environment_id: "capo_appconfig.types.name.Name"
    """<p>The environment ID.</p>"""
    deployment_number: "capo_appconfig.types.integer.Integer"
    """<p>The sequence number of the deployment.</p>"""
    allow_revert: NotRequired["capo_appconfig.types.boolean.Boolean"]
    """<p>A Boolean that enables AppConfig to rollback a <code>COMPLETED</code> deployment to the previous configuration version. This action moves the deployment to a status of <code>REVERTED</code>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: StopDeploymentRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> StopDeploymentRequest:
    out: StopDeploymentRequest = {}  # type: ignore[typeddict-item]
    if data.get("ApplicationId") is not None:
        out["application_id"] = data["ApplicationId"]
    else:
        out["application_id"] = ""
    if data.get("EnvironmentId") is not None:
        out["environment_id"] = data["EnvironmentId"]
    else:
        out["environment_id"] = ""
    if data.get("DeploymentNumber") is not None:
        out["deployment_number"] = data["DeploymentNumber"]
    else:
        out["deployment_number"] = 0
    return out
