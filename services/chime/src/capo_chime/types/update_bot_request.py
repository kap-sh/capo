"""Generated from Smithy shape ``com.amazonaws.chime#UpdateBotRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime.types.non_empty_string
    import capo_chime.types.nullable_boolean


class UpdateBotRequest(TypedDict, closed=True):
    account_id: "capo_chime.types.non_empty_string.NonEmptyString"
    """<p>The Amazon Chime account ID.</p>"""
    bot_id: "capo_chime.types.non_empty_string.NonEmptyString"
    """<p>The bot ID.</p>"""
    disabled: NotRequired["capo_chime.types.nullable_boolean.NullableBoolean"]
    """<p>When true, stops the specified bot from running in your account.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateBotRequest) -> dict:
    out: dict = {}
    if "disabled" in value:
        out["Disabled"] = value["disabled"]
    return out


def deserialize_json(data: dict) -> UpdateBotRequest:
    out: UpdateBotRequest = {}  # type: ignore[typeddict-item]
    if data.get("AccountId") is not None:
        out["account_id"] = data["AccountId"]
    else:
        out["account_id"] = ""
    if data.get("BotId") is not None:
        out["bot_id"] = data["BotId"]
    else:
        out["bot_id"] = ""
    if data.get("Disabled") is not None:
        out["disabled"] = data["Disabled"]
    return out
