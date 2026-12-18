"""Generated from Smithy shape ``com.amazonaws.appconfig#GetDeploymentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_appconfig.types.integer
    import capo_appconfig.types.name


class GetDeploymentRequest(TypedDict, closed=True):
    application_id: "capo_appconfig.types.name.Name"
    """<p>The ID of the application that includes the deployment you want to get. </p>"""
    environment_id: "capo_appconfig.types.name.Name"
    """<p>The ID of the environment that includes the deployment you want to get. </p>"""
    deployment_number: "capo_appconfig.types.integer.Integer"
    """<p>The sequence number of the deployment.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetDeploymentRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetDeploymentRequest:
    out: GetDeploymentRequest = {}  # type: ignore[typeddict-item]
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
