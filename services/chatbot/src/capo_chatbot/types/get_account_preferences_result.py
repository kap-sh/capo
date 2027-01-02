"""Generated from Smithy shape ``com.amazonaws.chatbot#GetAccountPreferencesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chatbot.types.account_preferences


class GetAccountPreferencesResult(TypedDict, closed=True):
    account_preferences: NotRequired[
        "capo_chatbot.types.account_preferences.AccountPreferences"
    ]
    """<p>The preferences related to AWS Chatbot usage in the calling AWS account.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetAccountPreferencesResult:
    out: GetAccountPreferencesResult = {}  # type: ignore[typeddict-item]
    if data.get("AccountPreferences") is not None:
        import capo_chatbot.types.account_preferences

        out["account_preferences"] = (
            capo_chatbot.types.account_preferences._deserialize_json(
                data["AccountPreferences"]
            )
        )
    return out
