"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#IdleUtilizationMetric``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_compute_optimizer.types.idle_dimensions
    import capo_compute_optimizer.types.idle_metric_name
    import capo_compute_optimizer.types.metric_statistic
    import capo_compute_optimizer.types.metric_value


class IdleUtilizationMetric(TypedDict, closed=True):
    name: NotRequired["capo_compute_optimizer.types.idle_metric_name.IdleMetricName"]
    """<p>The name of the utilization metric.</p>"""
    statistic: NotRequired[
        "capo_compute_optimizer.types.metric_statistic.MetricStatistic"
    ]
    """<p> The statistic of the utilization metric. </p> <p>The Compute Optimizer API, Command Line Interface (CLI), and SDKs return utilization metrics using only the <code>Maximum</code> statistic, which is the highest value observed during the specified period.</p> <p>The Compute Optimizer console displays graphs for some utilization metrics using the <code>Average</code> statistic, which is the value of <code>Sum</code> / <code>SampleCount</code> during the specified period. For more information, see <a href="https://docs.aws.amazon.com/compute-optimizer/latest/ug/viewing-recommendations.html">Viewing resource recommendations</a> in the <i>Compute Optimizer User Guide</i>. You can also get averaged utilization metric data for your resources using Amazon CloudWatch. For more information, see the <a href="https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/WhatIsCloudWatch.html">Amazon CloudWatch User Guide</a>.</p>"""
    value: "capo_compute_optimizer.types.metric_value.MetricValue"
    """<p>The value of the utilization metric.</p>"""
    dimensions: NotRequired[
        "capo_compute_optimizer.types.idle_dimensions.IdleDimensions"
    ]
    """<p>The dimensions of the utilization metric.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> IdleUtilizationMetric:
    out: IdleUtilizationMetric = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        import capo_compute_optimizer.types.idle_metric_name

        out["name"] = (
            capo_compute_optimizer.types.idle_metric_name._deserialize_aws_json_1_0(
                data["name"]
            )
        )
    if data.get("statistic") is not None:
        import capo_compute_optimizer.types.metric_statistic

        out["statistic"] = (
            capo_compute_optimizer.types.metric_statistic._deserialize_aws_json_1_0(
                data["statistic"]
            )
        )
    if data.get("value") is not None:
        out["value"] = float(data["value"])
    else:
        out["value"] = 0
    if data.get("dimensions") is not None:
        import capo_compute_optimizer.types.idle_dimensions

        out["dimensions"] = (
            capo_compute_optimizer.types.idle_dimensions._deserialize_aws_json_1_0(
                data["dimensions"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> IdleUtilizationMetric:
    out: IdleUtilizationMetric = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        import capo_compute_optimizer.types.idle_metric_name

        out["name"] = capo_compute_optimizer.types.idle_metric_name._deserialize_cbor(
            data["name"]
        )
    if data.get("statistic") is not None:
        import capo_compute_optimizer.types.metric_statistic

        out["statistic"] = (
            capo_compute_optimizer.types.metric_statistic._deserialize_cbor(
                data["statistic"]
            )
        )
    if data.get("value") is not None:
        out["value"] = float(data["value"])
    else:
        out["value"] = 0
    if data.get("dimensions") is not None:
        import capo_compute_optimizer.types.idle_dimensions

        out["dimensions"] = (
            capo_compute_optimizer.types.idle_dimensions._deserialize_cbor(
                data["dimensions"]
            )
        )
    return out
