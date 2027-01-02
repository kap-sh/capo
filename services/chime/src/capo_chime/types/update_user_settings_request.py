"""Generated from Smithy shape ``com.amazonaws.chime#UpdateUserSettingsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_chime.types.string
    import capo_chime.types.user_settings


class UpdateUserSettingsRequest(TypedDict, closed=True):
    account_id: "capo_chime.types.string.String"
    """<p>The Amazon Chime account ID.</p>"""
    user_id: "capo_chime.types.string.String"
    """<p>The user ID.</p>"""
    user_settings: "capo_chime.types.user_settings.UserSettings"
    """<p>The user settings to update.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateUserSettingsRequest) -> dict:
    out: dict = {}
    import capo_chime.types.user_settings

    out["UserSettings"] = capo_chime.types.user_settings._serialize_json(
        value["user_settings"]
    )
    return out
