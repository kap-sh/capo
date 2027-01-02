"""Generated from Smithy shape ``com.amazonaws.pinpoint#ListOfCampaignResponse``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint.types.campaign_response

ListOfCampaignResponse: TypeAlias = list[
    "capo_pinpoint.types.campaign_response.CampaignResponse"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListOfCampaignResponse:
    import capo_pinpoint.types.campaign_response

    out: ListOfCampaignResponse = []
    for item in data:
        if item is None:
            continue
        out.append(capo_pinpoint.types.campaign_response._deserialize_json(item))
    return out
