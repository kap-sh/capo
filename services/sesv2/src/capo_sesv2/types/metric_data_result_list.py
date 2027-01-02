"""Generated from Smithy shape ``com.amazonaws.sesv2#MetricDataResultList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sesv2.types.metric_data_result

MetricDataResultList: TypeAlias = list[
    "capo_sesv2.types.metric_data_result.MetricDataResult"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MetricDataResultList:
    import capo_sesv2.types.metric_data_result

    out: MetricDataResultList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_sesv2.types.metric_data_result._deserialize_json(item))
    return out
