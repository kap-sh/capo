"""Generated from Smithy shape ``com.amazonaws.iotfleetwise#DeleteCampaignRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iotfleetwise.types.campaign_name


class DeleteCampaignRequest(TypedDict, closed=True):
    name: "capo_iotfleetwise.types.campaign_name.campaignName"
    """<p> The name of the campaign to delete. </p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DeleteCampaignRequest) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    return out
