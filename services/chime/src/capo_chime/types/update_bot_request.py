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
def _serialize_json(value: UpdateBotRequest) -> dict:
    out: dict = {}
    if "disabled" in value:
        out["Disabled"] = value["disabled"]
    return out
