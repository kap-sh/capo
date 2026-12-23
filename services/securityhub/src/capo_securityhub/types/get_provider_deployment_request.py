"""Generated from Smithy shape ``com.amazonaws.securityhub#GetProviderDeploymentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.auto_deployment_resource_id


class GetProviderDeploymentRequest(TypedDict, closed=True):
    deployment_id: (
        "capo_securityhub.types.auto_deployment_resource_id.AutoDeploymentResourceId"
    )
    """<p>The identifier of the provider deployment to retrieve.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetProviderDeploymentRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetProviderDeploymentRequest:
    out: GetProviderDeploymentRequest = {}  # type: ignore[typeddict-item]
    if data.get("DeploymentId") is not None:
        out["deployment_id"] = data["DeploymentId"]
    else:
        out["deployment_id"] = ""
    return out
