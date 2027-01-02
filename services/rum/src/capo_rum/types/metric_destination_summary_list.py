"""Generated from Smithy shape ``com.amazonaws.rum#MetricDestinationSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rum.types.metric_destination_summary

MetricDestinationSummaryList: TypeAlias = list[
    "capo_rum.types.metric_destination_summary.MetricDestinationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MetricDestinationSummaryList:
    import capo_rum.types.metric_destination_summary

    out: MetricDestinationSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_rum.types.metric_destination_summary._deserialize_json(item))
    return out
