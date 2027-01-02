"""Generated from Smithy shape ``com.amazonaws.iotwireless#SummaryMetricQueryResults``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_wireless.types.summary_metric_query_result

SummaryMetricQueryResults: TypeAlias = list[
    "capo_iot_wireless.types.summary_metric_query_result.SummaryMetricQueryResult"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SummaryMetricQueryResults:
    import capo_iot_wireless.types.summary_metric_query_result

    out: SummaryMetricQueryResults = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iot_wireless.types.summary_metric_query_result._deserialize_json(item)
        )
    return out
