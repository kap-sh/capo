"""Generated from Smithy shape ``com.amazonaws.chime#UserSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_chime.errors import DeserializationError

if TYPE_CHECKING:
    import capo_chime.types.telephony_settings


class UserSettings(TypedDict, closed=True):
    telephony: "capo_chime.types.telephony_settings.TelephonySettings"
    """<p>The telephony settings associated with the user.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UserSettings) -> dict:
    out: dict = {}
    import capo_chime.types.telephony_settings

    out["Telephony"] = capo_chime.types.telephony_settings._serialize_json(
        value["telephony"]
    )
    return out


def _deserialize_json(data: dict) -> UserSettings:
    out: UserSettings = {}  # type: ignore[typeddict-item]
    if data.get("Telephony") is not None:
        import capo_chime.types.telephony_settings

        out["telephony"] = capo_chime.types.telephony_settings._deserialize_json(
            data["Telephony"]
        )
    else:
        raise DeserializationError("UserSettings.telephony required")
    return out
