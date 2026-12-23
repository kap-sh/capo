"""Generated from Smithy shape ``com.amazonaws.securityhub#StartProviderDeploymentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.auto_deployment_resource_id
    import capo_securityhub.types.client_token


class StartProviderDeploymentRequest(TypedDict, closed=True):
    deployment_id: (
        "capo_securityhub.types.auto_deployment_resource_id.AutoDeploymentResourceId"
    )
    """<p>The identifier of the provider deployment to start.</p>"""
    client_token: NotRequired["capo_securityhub.types.client_token.ClientToken"]
    """<p>A unique, case-sensitive identifier that you provide to make sure that the operation completes no more than one time. If this token matches a previous request, Security Hub returns the result of the first request and doesn't perform the operation again.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: StartProviderDeploymentRequest) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    return out


def deserialize_json(data: dict) -> StartProviderDeploymentRequest:
    out: StartProviderDeploymentRequest = {}  # type: ignore[typeddict-item]
    if data.get("DeploymentId") is not None:
        out["deployment_id"] = data["DeploymentId"]
    else:
        out["deployment_id"] = ""
    if data.get("ClientToken") is not None:
        out["client_token"] = data["ClientToken"]
    return out
