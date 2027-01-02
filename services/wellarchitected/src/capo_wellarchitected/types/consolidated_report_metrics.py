"""Generated from Smithy shape ``com.amazonaws.wellarchitected#ConsolidatedReportMetrics``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wellarchitected.types.consolidated_report_metric

ConsolidatedReportMetrics: TypeAlias = list[
    "capo_wellarchitected.types.consolidated_report_metric.ConsolidatedReportMetric"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ConsolidatedReportMetrics:
    import capo_wellarchitected.types.consolidated_report_metric

    out: ConsolidatedReportMetrics = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_wellarchitected.types.consolidated_report_metric._deserialize_json(
                item
            )
        )
    return out
