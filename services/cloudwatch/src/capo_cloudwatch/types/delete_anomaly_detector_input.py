"""Generated from Smithy shape ``com.amazonaws.cloudwatch#DeleteAnomalyDetectorInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch.types.anomaly_detector_id
    import capo_cloudwatch.types.anomaly_detector_metric_stat
    import capo_cloudwatch.types.dimensions
    import capo_cloudwatch.types.metric_math_anomaly_detector
    import capo_cloudwatch.types.metric_name
    import capo_cloudwatch.types.namespace
    import capo_cloudwatch.types.single_metric_anomaly_detector


class DeleteAnomalyDetectorInput(TypedDict, closed=True):
    anomaly_detector_id: NotRequired[
        "capo_cloudwatch.types.anomaly_detector_id.AnomalyDetectorId"
    ]
    """<p>Specifies the unique identifier of the anomaly detector to delete. If you specify this parameter, you do not need to specify a metric to identify the detector.</p>"""
    namespace: NotRequired["capo_cloudwatch.types.namespace.Namespace"]
    """<p>The namespace associated with the anomaly detection model to delete.</p>"""
    metric_name: NotRequired["capo_cloudwatch.types.metric_name.MetricName"]
    """<p>The metric name associated with the anomaly detection model to delete.</p>"""
    dimensions: NotRequired["capo_cloudwatch.types.dimensions.Dimensions"]
    """<p>The metric dimensions associated with the anomaly detection model to delete.</p>"""
    stat: NotRequired[
        "capo_cloudwatch.types.anomaly_detector_metric_stat.AnomalyDetectorMetricStat"
    ]
    """<p>The statistic associated with the anomaly detection model to delete.</p>"""
    single_metric_anomaly_detector: NotRequired[
        "capo_cloudwatch.types.single_metric_anomaly_detector.SingleMetricAnomalyDetector"
    ]
    """<p>A single metric anomaly detector to be deleted.</p> <p>When using <code>SingleMetricAnomalyDetector</code>, you cannot include the following parameters in the same operation:</p> <ul> <li> <p> <code>Dimensions</code>,</p> </li> <li> <p> <code>MetricName</code> </p> </li> <li> <p> <code>Namespace</code> </p> </li> <li> <p> <code>Stat</code> </p> </li> <li> <p>the <code>MetricMathAnomalyDetector</code> parameters of <code>DeleteAnomalyDetectorInput</code> </p> </li> </ul> <p>Instead, specify the single metric anomaly detector attributes as part of the <code>SingleMetricAnomalyDetector</code> property.</p>"""
    metric_math_anomaly_detector: NotRequired[
        "capo_cloudwatch.types.metric_math_anomaly_detector.MetricMathAnomalyDetector"
    ]
    """<p>The metric math anomaly detector to be deleted.</p> <p>When using <code>MetricMathAnomalyDetector</code>, you cannot include following parameters in the same operation:</p> <ul> <li> <p> <code>Dimensions</code>,</p> </li> <li> <p> <code>MetricName</code> </p> </li> <li> <p> <code>Namespace</code> </p> </li> <li> <p> <code>Stat</code> </p> </li> <li> <p>the <code>SingleMetricAnomalyDetector</code> parameters of <code>DeleteAnomalyDetectorInput</code> </p> </li> </ul> <p>Instead, specify the metric math anomaly detector attributes as part of the <code>MetricMathAnomalyDetector</code> property.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DeleteAnomalyDetectorInput) -> dict:
    out: dict = {}
    if "anomaly_detector_id" in value:
        out["AnomalyDetectorId"] = value["anomaly_detector_id"]
    if "namespace" in value:
        out["Namespace"] = value["namespace"]
    if "metric_name" in value:
        out["MetricName"] = value["metric_name"]
    if "dimensions" in value:
        import capo_cloudwatch.types.dimensions

        out["Dimensions"] = capo_cloudwatch.types.dimensions._serialize_aws_json_1_0(
            value["dimensions"]
        )
    if "stat" in value:
        out["Stat"] = value["stat"]
    if "single_metric_anomaly_detector" in value:
        import capo_cloudwatch.types.single_metric_anomaly_detector

        out["SingleMetricAnomalyDetector"] = (
            capo_cloudwatch.types.single_metric_anomaly_detector._serialize_aws_json_1_0(
                value["single_metric_anomaly_detector"]
            )
        )
    if "metric_math_anomaly_detector" in value:
        import capo_cloudwatch.types.metric_math_anomaly_detector

        out["MetricMathAnomalyDetector"] = (
            capo_cloudwatch.types.metric_math_anomaly_detector._serialize_aws_json_1_0(
                value["metric_math_anomaly_detector"]
            )
        )
    return out


# --- awsQuery ser/de ---
def _serialize_query(
    value: DeleteAnomalyDetectorInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "anomaly_detector_id" in value:
        pairs.append(
            (f"{key_prefix}AnomalyDetectorId", str(value["anomaly_detector_id"]))
        )
    if "namespace" in value:
        pairs.append((f"{key_prefix}Namespace", str(value["namespace"])))
    if "metric_name" in value:
        pairs.append((f"{key_prefix}MetricName", str(value["metric_name"])))
    if "dimensions" in value:
        import capo_cloudwatch.types.dimensions

        capo_cloudwatch.types.dimensions._serialize_query(
            value["dimensions"], pairs, f"{key_prefix}Dimensions"
        )
    if "stat" in value:
        pairs.append((f"{key_prefix}Stat", str(value["stat"])))
    if "single_metric_anomaly_detector" in value:
        import capo_cloudwatch.types.single_metric_anomaly_detector

        capo_cloudwatch.types.single_metric_anomaly_detector._serialize_query(
            value["single_metric_anomaly_detector"],
            pairs,
            f"{key_prefix}SingleMetricAnomalyDetector",
        )
    if "metric_math_anomaly_detector" in value:
        import capo_cloudwatch.types.metric_math_anomaly_detector

        capo_cloudwatch.types.metric_math_anomaly_detector._serialize_query(
            value["metric_math_anomaly_detector"],
            pairs,
            f"{key_prefix}MetricMathAnomalyDetector",
        )


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DeleteAnomalyDetectorInput) -> dict:
    out: dict = {}
    if "anomaly_detector_id" in value:
        out["AnomalyDetectorId"] = value["anomaly_detector_id"]
    if "namespace" in value:
        out["Namespace"] = value["namespace"]
    if "metric_name" in value:
        out["MetricName"] = value["metric_name"]
    if "dimensions" in value:
        import capo_cloudwatch.types.dimensions

        out["Dimensions"] = capo_cloudwatch.types.dimensions._serialize_cbor(
            value["dimensions"]
        )
    if "stat" in value:
        out["Stat"] = value["stat"]
    if "single_metric_anomaly_detector" in value:
        import capo_cloudwatch.types.single_metric_anomaly_detector

        out["SingleMetricAnomalyDetector"] = (
            capo_cloudwatch.types.single_metric_anomaly_detector._serialize_cbor(
                value["single_metric_anomaly_detector"]
            )
        )
    if "metric_math_anomaly_detector" in value:
        import capo_cloudwatch.types.metric_math_anomaly_detector

        out["MetricMathAnomalyDetector"] = (
            capo_cloudwatch.types.metric_math_anomaly_detector._serialize_cbor(
                value["metric_math_anomaly_detector"]
            )
        )
    return out
