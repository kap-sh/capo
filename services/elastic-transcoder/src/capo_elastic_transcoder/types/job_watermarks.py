"""Generated from Smithy shape ``com.amazonaws.elastictranscoder#JobWatermarks``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elastic_transcoder.types.job_watermark

JobWatermarks: TypeAlias = list[
    "capo_elastic_transcoder.types.job_watermark.JobWatermark"
]


# --- restJson1 ser/de ---
def _serialize_json(value: JobWatermarks) -> list:
    import capo_elastic_transcoder.types.job_watermark

    out: list = []
    for item in value:
        out.append(capo_elastic_transcoder.types.job_watermark._serialize_json(item))
    return out


def _deserialize_json(data: list) -> JobWatermarks:
    import capo_elastic_transcoder.types.job_watermark

    out: JobWatermarks = []
    for item in data:
        if item is None:
            continue
        out.append(capo_elastic_transcoder.types.job_watermark._deserialize_json(item))
    return out
