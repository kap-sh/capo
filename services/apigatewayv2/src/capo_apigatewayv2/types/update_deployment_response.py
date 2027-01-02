"""Generated from Smithy shape ``com.amazonaws.apigatewayv2#UpdateDeploymentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apigatewayv2.types.__boolean
    import capo_apigatewayv2.types.__string
    import capo_apigatewayv2.types.__timestamp_iso8601
    import capo_apigatewayv2.types.deployment_status
    import capo_apigatewayv2.types.id
    import capo_apigatewayv2.types.string_with_length_between0_and1024


class UpdateDeploymentResponse(TypedDict, closed=True):
    auto_deployed: NotRequired["capo_apigatewayv2.types.__boolean.__boolean"]
    """<p>Specifies whether a deployment was automatically released.</p>"""
    created_date: NotRequired[
        "capo_apigatewayv2.types.__timestamp_iso8601.__timestampIso8601"
    ]
    """<p>The date and time when the Deployment resource was created.</p>"""
    deployment_id: NotRequired["capo_apigatewayv2.types.id.Id"]
    """<p>The identifier for the deployment.</p>"""
    deployment_status: NotRequired[
        "capo_apigatewayv2.types.deployment_status.DeploymentStatus"
    ]
    """<p>The status of the deployment: PENDING, FAILED, or SUCCEEDED.</p>"""
    deployment_status_message: NotRequired["capo_apigatewayv2.types.__string.__string"]
    """<p>May contain additional feedback on the status of an API deployment.</p>"""
    description: NotRequired[
        "capo_apigatewayv2.types.string_with_length_between0_and1024.StringWithLengthBetween0And1024"
    ]
    """<p>The description for the deployment.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateDeploymentResponse:
    out: UpdateDeploymentResponse = {}  # type: ignore[typeddict-item]
    if data.get("autoDeployed") is not None:
        out["auto_deployed"] = data["autoDeployed"]
    if data.get("createdDate") is not None:
        import capo_apigatewayv2.types.__timestamp_iso8601

        out["created_date"] = (
            capo_apigatewayv2.types.__timestamp_iso8601._deserialize_json(
                data["createdDate"]
            )
        )
    if data.get("deploymentId") is not None:
        out["deployment_id"] = data["deploymentId"]
    if data.get("deploymentStatus") is not None:
        import capo_apigatewayv2.types.deployment_status

        out["deployment_status"] = (
            capo_apigatewayv2.types.deployment_status._deserialize_json(
                data["deploymentStatus"]
            )
        )
    if data.get("deploymentStatusMessage") is not None:
        out["deployment_status_message"] = data["deploymentStatusMessage"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    return out
