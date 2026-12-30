"""Generated from Smithy shape ``com.amazonaws.elastictranscoder#Pipelines``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elastic_transcoder.types.pipeline

Pipelines: TypeAlias = list["capo_elastic_transcoder.types.pipeline.Pipeline"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> Pipelines:
    import capo_elastic_transcoder.types.pipeline

    out: Pipelines = []
    for item in data:
        if item is None:
            continue
        out.append(capo_elastic_transcoder.types.pipeline.deserialize_json(item))
    return out
