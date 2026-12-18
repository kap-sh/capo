"""Generated from Smithy shape ``com.amazonaws.connectcampaigns#PauseCampaignRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connectcampaigns.types.campaign_id


class PauseCampaignRequest(TypedDict, closed=True):
    id: "capo_connectcampaigns.types.campaign_id.CampaignId"


# --- restJson1 ser/de ---
def serialize_json(value: PauseCampaignRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> PauseCampaignRequest:
    out: PauseCampaignRequest = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    return out
