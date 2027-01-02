"""Generated from Smithy shape ``com.amazonaws.elastictranscoder#PresetWatermarks``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elastic_transcoder.types.preset_watermark

PresetWatermarks: TypeAlias = list[
    "capo_elastic_transcoder.types.preset_watermark.PresetWatermark"
]


# --- restJson1 ser/de ---
def _serialize_json(value: PresetWatermarks) -> list:
    import capo_elastic_transcoder.types.preset_watermark

    out: list = []
    for item in value:
        out.append(capo_elastic_transcoder.types.preset_watermark._serialize_json(item))
    return out


def _deserialize_json(data: list) -> PresetWatermarks:
    import capo_elastic_transcoder.types.preset_watermark

    out: PresetWatermarks = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_elastic_transcoder.types.preset_watermark._deserialize_json(item)
        )
    return out
