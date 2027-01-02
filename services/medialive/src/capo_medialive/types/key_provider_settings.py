"""Generated from Smithy shape ``com.amazonaws.medialive#KeyProviderSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.static_key_settings


class KeyProviderSettings(TypedDict, closed=True):
    static_key_settings: NotRequired[
        "capo_medialive.types.static_key_settings.StaticKeySettings"
    ]


# --- restJson1 ser/de ---
def _serialize_json(value: KeyProviderSettings) -> dict:
    out: dict = {}
    if "static_key_settings" in value:
        import capo_medialive.types.static_key_settings

        out["staticKeySettings"] = (
            capo_medialive.types.static_key_settings._serialize_json(
                value["static_key_settings"]
            )
        )
    return out


def _deserialize_json(data: dict) -> KeyProviderSettings:
    out: KeyProviderSettings = {}  # type: ignore[typeddict-item]
    if data.get("staticKeySettings") is not None:
        import capo_medialive.types.static_key_settings

        out["static_key_settings"] = (
            capo_medialive.types.static_key_settings._deserialize_json(
                data["staticKeySettings"]
            )
        )
    return out
