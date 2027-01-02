"""Generated from Smithy shape ``com.amazonaws.wellarchitected#ConsolidatedReportMetric``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_wellarchitected.types.lens_metrics
    import capo_wellarchitected.types.lenses_applied_count
    import capo_wellarchitected.types.metric_type
    import capo_wellarchitected.types.risk_counts
    import capo_wellarchitected.types.workload_arn
    import capo_wellarchitected.types.workload_id
    import capo_wellarchitected.types.workload_name


class ConsolidatedReportMetric(TypedDict, closed=True):
    metric_type: NotRequired["capo_wellarchitected.types.metric_type.MetricType"]
    """<p>The metric type of a metric in the consolidated report. Currently only WORKLOAD metric types are supported.</p>"""
    risk_counts: NotRequired["capo_wellarchitected.types.risk_counts.RiskCounts"]
    workload_id: NotRequired["capo_wellarchitected.types.workload_id.WorkloadId"]
    workload_name: NotRequired["capo_wellarchitected.types.workload_name.WorkloadName"]
    workload_arn: NotRequired["capo_wellarchitected.types.workload_arn.WorkloadArn"]
    updated_at: NotRequired["datetime.datetime"]
    """<p>The date and time when the consolidated report metric was last updated.</p>"""
    lenses: NotRequired["capo_wellarchitected.types.lens_metrics.LensMetrics"]
    """<p>The metrics for the lenses in the workload.</p>"""
    lenses_applied_count: NotRequired[
        "capo_wellarchitected.types.lenses_applied_count.LensesAppliedCount"
    ]
    """<p>The total number of lenses applied to the workload.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ConsolidatedReportMetric:
    out: ConsolidatedReportMetric = {}  # type: ignore[typeddict-item]
    if data.get("MetricType") is not None:
        import capo_wellarchitected.types.metric_type

        out["metric_type"] = capo_wellarchitected.types.metric_type._deserialize_json(
            data["MetricType"]
        )
    if data.get("RiskCounts") is not None:
        import capo_wellarchitected.types.risk_counts

        out["risk_counts"] = capo_wellarchitected.types.risk_counts._deserialize_json(
            data["RiskCounts"]
        )
    if data.get("WorkloadId") is not None:
        out["workload_id"] = data["WorkloadId"]
    if data.get("WorkloadName") is not None:
        out["workload_name"] = data["WorkloadName"]
    if data.get("WorkloadArn") is not None:
        out["workload_arn"] = data["WorkloadArn"]
    if data.get("UpdatedAt") is not None:
        import capo_wellarchitected.types._prelude.timestamp

        out["updated_at"] = (
            capo_wellarchitected.types._prelude.timestamp._deserialize_json(
                data["UpdatedAt"]
            )
        )
    if data.get("Lenses") is not None:
        import capo_wellarchitected.types.lens_metrics

        out["lenses"] = capo_wellarchitected.types.lens_metrics._deserialize_json(
            data["Lenses"]
        )
    if data.get("LensesAppliedCount") is not None:
        out["lenses_applied_count"] = data["LensesAppliedCount"]
    return out
