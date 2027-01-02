"""Generated from Smithy shape ``com.amazonaws.connect#SourceCampaign``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.campaign_id
    import capo_connect.types.outbound_request_id


class SourceCampaign(TypedDict, closed=True):
    campaign_id: NotRequired["capo_connect.types.campaign_id.CampaignId"]
    """<p>A unique identifier for a campaign.</p>"""
    outbound_request_id: NotRequired[
        "capo_connect.types.outbound_request_id.OutboundRequestId"
    ]
    """<p>A unique identifier for a each request part of same campaign.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SourceCampaign) -> dict:
    out: dict = {}
    if "campaign_id" in value:
        out["CampaignId"] = value["campaign_id"]
    if "outbound_request_id" in value:
        out["OutboundRequestId"] = value["outbound_request_id"]
    return out
