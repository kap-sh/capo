"""Generated from Smithy shape ``com.amazonaws.sagemaker#CreateHubContentReferenceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.hub_arn
    import capo_sagemaker.types.hub_content_arn


class CreateHubContentReferenceResponse(TypedDict, closed=True):
    hub_arn: NotRequired["capo_sagemaker.types.hub_arn.HubArn"]
    """<p>The ARN of the hub that the hub content reference was added to.</p>"""
    hub_content_arn: NotRequired["capo_sagemaker.types.hub_content_arn.HubContentArn"]
    """<p>The ARN of the hub content.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateHubContentReferenceResponse:
    out: CreateHubContentReferenceResponse = {}  # type: ignore[typeddict-item]
    if data.get("HubArn") is not None:
        out["hub_arn"] = data["HubArn"]
    if data.get("HubContentArn") is not None:
        out["hub_content_arn"] = data["HubContentArn"]
    return out
