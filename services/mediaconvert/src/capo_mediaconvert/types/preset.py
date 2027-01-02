"""Generated from Smithy shape ``com.amazonaws.mediaconvert#Preset``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconvert.types.__string
    import capo_mediaconvert.types.__timestamp_unix
    import capo_mediaconvert.types.preset_settings
    import capo_mediaconvert.types.type


class Preset(TypedDict, closed=True):
    arn: NotRequired["capo_mediaconvert.types.__string.__string"]
    """An identifier for this resource that is unique within all of AWS."""
    category: NotRequired["capo_mediaconvert.types.__string.__string"]
    """An optional category you create to organize your presets."""
    created_at: NotRequired["capo_mediaconvert.types.__timestamp_unix.__timestampUnix"]
    """The timestamp in epoch seconds for preset creation."""
    description: NotRequired["capo_mediaconvert.types.__string.__string"]
    """An optional description you create for each preset."""
    last_updated: NotRequired[
        "capo_mediaconvert.types.__timestamp_unix.__timestampUnix"
    ]
    """The timestamp in epoch seconds when the preset was last updated."""
    name: NotRequired["capo_mediaconvert.types.__string.__string"]
    """A name you create for each preset. Each name must be unique within your account."""
    settings: NotRequired["capo_mediaconvert.types.preset_settings.PresetSettings"]
    """Settings for preset"""
    type: NotRequired["capo_mediaconvert.types.type.Type"]
    """A preset can be of two types: system or custom. System or built-in preset can't be modified or deleted by the user."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Preset:
    out: Preset = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("category") is not None:
        out["category"] = data["category"]
    if data.get("createdAt") is not None:
        import capo_mediaconvert.types.__timestamp_unix

        out["created_at"] = capo_mediaconvert.types.__timestamp_unix._deserialize_json(
            data["createdAt"]
        )
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("lastUpdated") is not None:
        import capo_mediaconvert.types.__timestamp_unix

        out["last_updated"] = (
            capo_mediaconvert.types.__timestamp_unix._deserialize_json(
                data["lastUpdated"]
            )
        )
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("settings") is not None:
        import capo_mediaconvert.types.preset_settings

        out["settings"] = capo_mediaconvert.types.preset_settings._deserialize_json(
            data["settings"]
        )
    if data.get("type") is not None:
        import capo_mediaconvert.types.type

        out["type"] = capo_mediaconvert.types.type._deserialize_json(data["type"])
    return out
