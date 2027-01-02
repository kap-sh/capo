"""Generated from Smithy shape ``com.amazonaws.elastictranscoder#CaptionFormats``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elastic_transcoder.types.caption_format

CaptionFormats: TypeAlias = list[
    "capo_elastic_transcoder.types.caption_format.CaptionFormat"
]


# --- restJson1 ser/de ---
def _serialize_json(value: CaptionFormats) -> list:
    import capo_elastic_transcoder.types.caption_format

    out: list = []
    for item in value:
        out.append(capo_elastic_transcoder.types.caption_format._serialize_json(item))
    return out


def _deserialize_json(data: list) -> CaptionFormats:
    import capo_elastic_transcoder.types.caption_format

    out: CaptionFormats = []
    for item in data:
        if item is None:
            continue
        out.append(capo_elastic_transcoder.types.caption_format._deserialize_json(item))
    return out
