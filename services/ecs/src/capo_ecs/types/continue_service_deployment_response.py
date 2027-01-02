"""Generated from Smithy shape ``com.amazonaws.ecs#ContinueServiceDeploymentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.string


class ContinueServiceDeploymentResponse(TypedDict, closed=True):
    service_deployment_arn: NotRequired["capo_ecs.types.string.String"]
    """<p>The ARN of the service deployment that was continued or rolled back.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ContinueServiceDeploymentResponse:
    out: ContinueServiceDeploymentResponse = {}  # type: ignore[typeddict-item]
    if data.get("serviceDeploymentArn") is not None:
        out["service_deployment_arn"] = data["serviceDeploymentArn"]
    return out
