"""Generated from Smithy shape ``com.amazonaws.codeguruprofiler#FrameMetricData``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codeguruprofiler.types.frame_metric_datum

FrameMetricData: TypeAlias = list[
    "capo_codeguruprofiler.types.frame_metric_datum.FrameMetricDatum"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FrameMetricData:
    import capo_codeguruprofiler.types.frame_metric_datum

    out: FrameMetricData = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codeguruprofiler.types.frame_metric_datum._deserialize_json(item)
        )
    return out
