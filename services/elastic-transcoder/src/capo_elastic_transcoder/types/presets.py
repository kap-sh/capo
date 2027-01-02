"""Generated from Smithy shape ``com.amazonaws.elastictranscoder#Presets``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elastic_transcoder.types.preset

Presets: TypeAlias = list["capo_elastic_transcoder.types.preset.Preset"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Presets:
    import capo_elastic_transcoder.types.preset

    out: Presets = []
    for item in data:
        if item is None:
            continue
        out.append(capo_elastic_transcoder.types.preset._deserialize_json(item))
    return out
