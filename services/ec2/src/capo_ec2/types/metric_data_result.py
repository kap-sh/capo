"""Generated from Smithy shape ``com.amazonaws.ec2#MetricDataResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.capacity_manager_dimension
    import capo_ec2.types.metric_value_set
    import capo_ec2.types.millisecond_date_time


class MetricDataResult(TypedDict, closed=True):
    dimension: NotRequired[
        "capo_ec2.types.capacity_manager_dimension.CapacityManagerDimension"
    ]
    """<p> The dimension values that identify this specific data point, such as account ID, region, and instance family. </p>"""
    timestamp: NotRequired["capo_ec2.types.millisecond_date_time.MillisecondDateTime"]
    """<p> The timestamp for this data point, indicating when the capacity usage occurred. </p>"""
    metric_values: NotRequired["capo_ec2.types.metric_value_set.MetricValueSet"]
    """<p> The metric values and statistics for this data point, containing the actual capacity usage numbers. </p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> MetricDataResult:
    out: MetricDataResult = {}  # type: ignore[typeddict-item]
    child_dimension = el.find("dimension")
    if child_dimension is not None:
        import capo_ec2.types.capacity_manager_dimension

        out["dimension"] = (
            capo_ec2.types.capacity_manager_dimension._deserialize_ec2_query(
                child_dimension
            )
        )
    child_timestamp = el.find("timestamp")
    if child_timestamp is not None:
        import capo_ec2.types.millisecond_date_time

        out["timestamp"] = capo_ec2.types.millisecond_date_time._deserialize_ec2_query(
            child_timestamp
        )
    child_metric_values = el.find("metricValueSet")
    if child_metric_values is not None:
        import capo_ec2.types.metric_value_set

        out["metric_values"] = capo_ec2.types.metric_value_set._deserialize_ec2_query(
            child_metric_values
        )
    return out
