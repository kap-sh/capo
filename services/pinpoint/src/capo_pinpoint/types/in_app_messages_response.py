"""Generated from Smithy shape ``com.amazonaws.pinpoint#InAppMessagesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.list_of_in_app_message_campaign


class InAppMessagesResponse(TypedDict, closed=True):
    in_app_message_campaigns: NotRequired[
        "capo_pinpoint.types.list_of_in_app_message_campaign.ListOfInAppMessageCampaign"
    ]
    """<p>List of targeted in-app message campaigns.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InAppMessagesResponse:
    out: InAppMessagesResponse = {}  # type: ignore[typeddict-item]
    if data.get("InAppMessageCampaigns") is not None:
        import capo_pinpoint.types.list_of_in_app_message_campaign

        out["in_app_message_campaigns"] = (
            capo_pinpoint.types.list_of_in_app_message_campaign._deserialize_json(
                data["InAppMessageCampaigns"]
            )
        )
    return out
