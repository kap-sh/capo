"""Generated from Smithy shape ``com.amazonaws.connectcampaigns#DescribeCampaignResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connectcampaigns.types.campaign


class DescribeCampaignResponse(TypedDict, closed=True):
    campaign: NotRequired["capo_connectcampaigns.types.campaign.Campaign"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeCampaignResponse:
    out: DescribeCampaignResponse = {}  # type: ignore[typeddict-item]
    if data.get("campaign") is not None:
        import capo_connectcampaigns.types.campaign

        out["campaign"] = capo_connectcampaigns.types.campaign._deserialize_json(
            data["campaign"]
        )
    return out
