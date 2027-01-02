"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#ECSServiceProjectedMetric``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_compute_optimizer.types.ecs_service_metric_name
    import capo_compute_optimizer.types.metric_values
    import capo_compute_optimizer.types.timestamps


class ECSServiceProjectedMetric(TypedDict, closed=True):
    name: NotRequired[
        "capo_compute_optimizer.types.ecs_service_metric_name.ECSServiceMetricName"
    ]
    """<p> The name of the projected metric. </p> <p>The following metrics are available:</p> <ul> <li> <p> <code>Cpu</code> — The percentage of allocated compute units that are currently in use on the service tasks.</p> </li> <li> <p> <code>Memory</code> — The percentage of memory that's currently in use on the service tasks.</p> </li> </ul>"""
    timestamps: NotRequired["capo_compute_optimizer.types.timestamps.Timestamps"]
    """<p> The timestamps of the projected metric. </p>"""
    upper_bound_values: NotRequired[
        "capo_compute_optimizer.types.metric_values.MetricValues"
    ]
    """<p> The upper bound values for the projected metric. </p>"""
    lower_bound_values: NotRequired[
        "capo_compute_optimizer.types.metric_values.MetricValues"
    ]
    """<p> The lower bound values for the projected metric. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ECSServiceProjectedMetric:
    out: ECSServiceProjectedMetric = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        import capo_compute_optimizer.types.ecs_service_metric_name

        out["name"] = (
            capo_compute_optimizer.types.ecs_service_metric_name._deserialize_aws_json_1_0(
                data["name"]
            )
        )
    if data.get("timestamps") is not None:
        import capo_compute_optimizer.types.timestamps

        out["timestamps"] = (
            capo_compute_optimizer.types.timestamps._deserialize_aws_json_1_0(
                data["timestamps"]
            )
        )
    if data.get("upperBoundValues") is not None:
        import capo_compute_optimizer.types.metric_values

        out["upper_bound_values"] = (
            capo_compute_optimizer.types.metric_values._deserialize_aws_json_1_0(
                data["upperBoundValues"]
            )
        )
    if data.get("lowerBoundValues") is not None:
        import capo_compute_optimizer.types.metric_values

        out["lower_bound_values"] = (
            capo_compute_optimizer.types.metric_values._deserialize_aws_json_1_0(
                data["lowerBoundValues"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ECSServiceProjectedMetric:
    out: ECSServiceProjectedMetric = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        import capo_compute_optimizer.types.ecs_service_metric_name

        out["name"] = (
            capo_compute_optimizer.types.ecs_service_metric_name._deserialize_cbor(
                data["name"]
            )
        )
    if data.get("timestamps") is not None:
        import capo_compute_optimizer.types.timestamps

        out["timestamps"] = capo_compute_optimizer.types.timestamps._deserialize_cbor(
            data["timestamps"]
        )
    if data.get("upperBoundValues") is not None:
        import capo_compute_optimizer.types.metric_values

        out["upper_bound_values"] = (
            capo_compute_optimizer.types.metric_values._deserialize_cbor(
                data["upperBoundValues"]
            )
        )
    if data.get("lowerBoundValues") is not None:
        import capo_compute_optimizer.types.metric_values

        out["lower_bound_values"] = (
            capo_compute_optimizer.types.metric_values._deserialize_cbor(
                data["lowerBoundValues"]
            )
        )
    return out
