"""Generated from Smithy shape ``com.amazonaws.mediaconvert#CreatePresetRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconvert.types.__map_of__string
    import capo_mediaconvert.types.__string
    import capo_mediaconvert.types.preset_settings


class CreatePresetRequest(TypedDict, closed=True):
    category: NotRequired["capo_mediaconvert.types.__string.__string"]
    """Optional. A category for the preset you are creating."""
    description: NotRequired["capo_mediaconvert.types.__string.__string"]
    """Optional. A description of the preset you are creating."""
    name: NotRequired["capo_mediaconvert.types.__string.__string"]
    """The name of the preset you are creating."""
    settings: NotRequired["capo_mediaconvert.types.preset_settings.PresetSettings"]
    """Settings for preset"""
    tags: NotRequired["capo_mediaconvert.types.__map_of__string.__mapOf__string"]
    """The tags that you want to add to the resource. You can tag resources with a key-value pair or with only a key."""


# --- restJson1 ser/de ---
def _serialize_json(value: CreatePresetRequest) -> dict:
    out: dict = {}
    if "category" in value:
        out["category"] = value["category"]
    if "description" in value:
        out["description"] = value["description"]
    if "name" in value:
        out["name"] = value["name"]
    if "settings" in value:
        import capo_mediaconvert.types.preset_settings

        out["settings"] = capo_mediaconvert.types.preset_settings._serialize_json(
            value["settings"]
        )
    if "tags" in value:
        import capo_mediaconvert.types.__map_of__string

        out["tags"] = capo_mediaconvert.types.__map_of__string._serialize_json(
            value["tags"]
        )
    return out
