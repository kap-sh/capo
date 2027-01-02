"""Generated from Smithy shape ``com.amazonaws.autoscaling#PredictiveScalingCustomizedCapacityMetric``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_auto_scaling._protocol.xml import Element

if TYPE_CHECKING:
    import capo_auto_scaling.types.metric_data_queries


class PredictiveScalingCustomizedCapacityMetric(TypedDict, closed=True):
    metric_data_queries: NotRequired[
        "capo_auto_scaling.types.metric_data_queries.MetricDataQueries"
    ]
    """<p>One or more metric data queries to provide the data points for a capacity metric. Use multiple metric data queries only if you are performing a math expression on returned data. </p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: PredictiveScalingCustomizedCapacityMetric,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "metric_data_queries" in value:
        import capo_auto_scaling.types.metric_data_queries

        capo_auto_scaling.types.metric_data_queries._serialize_query(
            value["metric_data_queries"], pairs, f"{key_prefix}MetricDataQueries"
        )


def _deserialize_query(el: Element) -> PredictiveScalingCustomizedCapacityMetric:
    out: PredictiveScalingCustomizedCapacityMetric = {}  # type: ignore[typeddict-item]
    child_metric_data_queries = el.find("MetricDataQueries")
    if child_metric_data_queries is not None:
        import capo_auto_scaling.types.metric_data_queries

        out["metric_data_queries"] = (
            capo_auto_scaling.types.metric_data_queries._deserialize_query(
                child_metric_data_queries
            )
        )
    return out
