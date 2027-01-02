"""Generated from Smithy shape ``com.amazonaws.elastictranscoder#Composition``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elastic_transcoder.types.clip

Composition: TypeAlias = list["capo_elastic_transcoder.types.clip.Clip"]


# --- restJson1 ser/de ---
def _serialize_json(value: Composition) -> list:
    import capo_elastic_transcoder.types.clip

    out: list = []
    for item in value:
        out.append(capo_elastic_transcoder.types.clip._serialize_json(item))
    return out


def _deserialize_json(data: list) -> Composition:
    import capo_elastic_transcoder.types.clip

    out: Composition = []
    for item in data:
        if item is None:
            continue
        out.append(capo_elastic_transcoder.types.clip._deserialize_json(item))
    return out
