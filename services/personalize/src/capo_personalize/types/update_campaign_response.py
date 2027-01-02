"""Generated from Smithy shape ``com.amazonaws.personalize#UpdateCampaignResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_personalize.types.arn


class UpdateCampaignResponse(TypedDict, closed=True):
    campaign_arn: NotRequired["capo_personalize.types.arn.Arn"]
    """<p>The same campaign ARN as given in the request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateCampaignResponse:
    out: UpdateCampaignResponse = {}  # type: ignore[typeddict-item]
    if data.get("campaignArn") is not None:
        out["campaign_arn"] = data["campaignArn"]
    return out
