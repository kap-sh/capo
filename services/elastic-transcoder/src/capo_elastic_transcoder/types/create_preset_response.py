"""Generated from Smithy shape ``com.amazonaws.elastictranscoder#CreatePresetResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elastic_transcoder.types.preset
    import capo_elastic_transcoder.types.string


class CreatePresetResponse(TypedDict, closed=True):
    preset: NotRequired["capo_elastic_transcoder.types.preset.Preset"]
    """<p>A section of the response body that provides information about the preset that is created.</p>"""
    warning: NotRequired["capo_elastic_transcoder.types.string.String"]
    """<p>If the preset settings don't comply with the standards for the video codec but Elastic Transcoder created the preset, this message explains the reason the preset settings don't meet the standard. Elastic Transcoder created the preset because the settings might produce acceptable output.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreatePresetResponse:
    out: CreatePresetResponse = {}  # type: ignore[typeddict-item]
    if data.get("Preset") is not None:
        import capo_elastic_transcoder.types.preset

        out["preset"] = capo_elastic_transcoder.types.preset._deserialize_json(
            data["Preset"]
        )
    if data.get("Warning") is not None:
        out["warning"] = data["Warning"]
    return out
