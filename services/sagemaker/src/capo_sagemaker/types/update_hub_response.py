"""Generated from Smithy shape ``com.amazonaws.sagemaker#UpdateHubResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.hub_arn


class UpdateHubResponse(TypedDict, closed=True):
    hub_arn: NotRequired["capo_sagemaker.types.hub_arn.HubArn"]
    """<p>The Amazon Resource Name (ARN) of the updated hub.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateHubResponse:
    out: UpdateHubResponse = {}  # type: ignore[typeddict-item]
    if data.get("HubArn") is not None:
        out["hub_arn"] = data["HubArn"]
    return out
