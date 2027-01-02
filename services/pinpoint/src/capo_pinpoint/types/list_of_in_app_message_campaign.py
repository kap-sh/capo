"""Generated from Smithy shape ``com.amazonaws.pinpoint#ListOfInAppMessageCampaign``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint.types.in_app_message_campaign

ListOfInAppMessageCampaign: TypeAlias = list[
    "capo_pinpoint.types.in_app_message_campaign.InAppMessageCampaign"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListOfInAppMessageCampaign:
    import capo_pinpoint.types.in_app_message_campaign

    out: ListOfInAppMessageCampaign = []
    for item in data:
        if item is None:
            continue
        out.append(capo_pinpoint.types.in_app_message_campaign._deserialize_json(item))
    return out
