"""Generated from Smithy shape ``com.amazonaws.mediaconvert#UpdatePresetResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconvert.types.preset


class UpdatePresetResponse(TypedDict, closed=True):
    preset: NotRequired["capo_mediaconvert.types.preset.Preset"]
    """A preset is a collection of preconfigured media conversion settings that you want MediaConvert to apply to the output during the conversion process."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdatePresetResponse:
    out: UpdatePresetResponse = {}  # type: ignore[typeddict-item]
    if data.get("preset") is not None:
        import capo_mediaconvert.types.preset

        out["preset"] = capo_mediaconvert.types.preset._deserialize_json(data["preset"])
    return out
