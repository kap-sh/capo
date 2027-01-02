"""Generated from Smithy shape ``com.amazonaws.sagemaker#HubAccessConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.hub_content_arn


class HubAccessConfig(TypedDict, closed=True):
    hub_content_arn: NotRequired["capo_sagemaker.types.hub_content_arn.HubContentArn"]
    """<p>The ARN of your private model hub content. This should be a <code>ModelReference</code> resource type that points to a SageMaker JumpStart public hub model.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: HubAccessConfig) -> dict:
    out: dict = {}
    if "hub_content_arn" in value:
        out["HubContentArn"] = value["hub_content_arn"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> HubAccessConfig:
    out: HubAccessConfig = {}  # type: ignore[typeddict-item]
    if data.get("HubContentArn") is not None:
        out["hub_content_arn"] = data["HubContentArn"]
    return out
