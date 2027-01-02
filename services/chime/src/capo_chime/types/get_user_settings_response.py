"""Generated from Smithy shape ``com.amazonaws.chime#GetUserSettingsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime.types.user_settings


class GetUserSettingsResponse(TypedDict, closed=True):
    user_settings: NotRequired["capo_chime.types.user_settings.UserSettings"]
    """<p>The user settings.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetUserSettingsResponse:
    out: GetUserSettingsResponse = {}  # type: ignore[typeddict-item]
    if data.get("UserSettings") is not None:
        import capo_chime.types.user_settings

        out["user_settings"] = capo_chime.types.user_settings._deserialize_json(
            data["UserSettings"]
        )
    return out
