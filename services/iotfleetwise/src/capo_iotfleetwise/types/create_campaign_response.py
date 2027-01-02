"""Generated from Smithy shape ``com.amazonaws.iotfleetwise#CreateCampaignResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotfleetwise.types.campaign_arn
    import capo_iotfleetwise.types.campaign_name


class CreateCampaignResponse(TypedDict, closed=True):
    name: NotRequired["capo_iotfleetwise.types.campaign_name.campaignName"]
    """<p>The name of the created campaign.</p>"""
    arn: NotRequired["capo_iotfleetwise.types.campaign_arn.campaignArn"]
    """<p> The ARN of the created campaign. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> CreateCampaignResponse:
    out: CreateCampaignResponse = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    return out
