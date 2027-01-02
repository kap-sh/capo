"""Generated from Smithy shape ``com.amazonaws.cloudwatch#PutAnomalyDetectorInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch.types.anomaly_detector_configuration
    import capo_cloudwatch.types.anomaly_detector_metric_stat
    import capo_cloudwatch.types.dimensions
    import capo_cloudwatch.types.metric_characteristics
    import capo_cloudwatch.types.metric_math_anomaly_detector
    import capo_cloudwatch.types.metric_name
    import capo_cloudwatch.types.namespace
    import capo_cloudwatch.types.single_metric_anomaly_detector


class PutAnomalyDetectorInput(TypedDict, closed=True):
    namespace: NotRequired["capo_cloudwatch.types.namespace.Namespace"]
    """<p>The namespace of the metric to create the anomaly detection model for.</p>"""
    metric_name: NotRequired["capo_cloudwatch.types.metric_name.MetricName"]
    """<p>The name of the metric to create the anomaly detection model for.</p>"""
    dimensions: NotRequired["capo_cloudwatch.types.dimensions.Dimensions"]
    """<p>The metric dimensions to create the anomaly detection model for.</p>"""
    stat: NotRequired[
        "capo_cloudwatch.types.anomaly_detector_metric_stat.AnomalyDetectorMetricStat"
    ]
    """<p>The statistic to use for the metric and the anomaly detection model.</p>"""
    configuration: NotRequired[
        "capo_cloudwatch.types.anomaly_detector_configuration.AnomalyDetectorConfiguration"
    ]
    """<p>The configuration specifies details about how the anomaly detection model is to be trained, including time ranges to exclude when training and updating the model. You can specify as many as 10 time ranges.</p> <p>The configuration can also include the time zone to use for the metric.</p>"""
    metric_characteristics: NotRequired[
        "capo_cloudwatch.types.metric_characteristics.MetricCharacteristics"
    ]
    """<p>Use this object to include parameters to provide information about your metric to CloudWatch to help it build more accurate anomaly detection models. Currently, it includes the <code>PeriodicSpikes</code> parameter.</p>"""
    single_metric_anomaly_detector: NotRequired[
        "capo_cloudwatch.types.single_metric_anomaly_detector.SingleMetricAnomalyDetector"
    ]
    """<p>A single metric anomaly detector to be created.</p> <p>When using <code>SingleMetricAnomalyDetector</code>, you cannot include the following parameters in the same operation:</p> <ul> <li> <p> <code>Dimensions</code> </p> </li> <li> <p> <code>MetricName</code> </p> </li> <li> <p> <code>Namespace</code> </p> </li> <li> <p> <code>Stat</code> </p> </li> <li> <p>the <code>MetricMathAnomalyDetector</code> parameters of <code>PutAnomalyDetectorInput</code> </p> </li> </ul> <p>Instead, specify the single metric anomaly detector attributes as part of the property <code>SingleMetricAnomalyDetector</code>.</p>"""
    metric_math_anomaly_detector: NotRequired[
        "capo_cloudwatch.types.metric_math_anomaly_detector.MetricMathAnomalyDetector"
    ]
    """<p>The metric math anomaly detector to be created.</p> <p>When using <code>MetricMathAnomalyDetector</code>, you cannot include the following parameters in the same operation:</p> <ul> <li> <p> <code>Dimensions</code> </p> </li> <li> <p> <code>MetricName</code> </p> </li> <li> <p> <code>Namespace</code> </p> </li> <li> <p> <code>Stat</code> </p> </li> <li> <p>the <code>SingleMetricAnomalyDetector</code> parameters of <code>PutAnomalyDetectorInput</code> </p> </li> </ul> <p>Instead, specify the metric math anomaly detector attributes as part of the property <code>MetricMathAnomalyDetector</code>.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: PutAnomalyDetectorInput) -> dict:
    out: dict = {}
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
    if "configuration" in value:
        import capo_cloudwatch.types.anomaly_detector_configuration

        out["Configuration"] = (
            capo_cloudwatch.types.anomaly_detector_configuration._serialize_aws_json_1_0(
                value["configuration"]
            )
        )
    if "metric_characteristics" in value:
        import capo_cloudwatch.types.metric_characteristics

        out["MetricCharacteristics"] = (
            capo_cloudwatch.types.metric_characteristics._serialize_aws_json_1_0(
                value["metric_characteristics"]
            )
        )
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
    value: PutAnomalyDetectorInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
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
    if "configuration" in value:
        import capo_cloudwatch.types.anomaly_detector_configuration

        capo_cloudwatch.types.anomaly_detector_configuration._serialize_query(
            value["configuration"], pairs, f"{key_prefix}Configuration"
        )
    if "metric_characteristics" in value:
        import capo_cloudwatch.types.metric_characteristics

        capo_cloudwatch.types.metric_characteristics._serialize_query(
            value["metric_characteristics"], pairs, f"{key_prefix}MetricCharacteristics"
        )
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
def _serialize_cbor(value: PutAnomalyDetectorInput) -> dict:
    out: dict = {}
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
    if "configuration" in value:
        import capo_cloudwatch.types.anomaly_detector_configuration

        out["Configuration"] = (
            capo_cloudwatch.types.anomaly_detector_configuration._serialize_cbor(
                value["configuration"]
            )
        )
    if "metric_characteristics" in value:
        import capo_cloudwatch.types.metric_characteristics

        out["MetricCharacteristics"] = (
            capo_cloudwatch.types.metric_characteristics._serialize_cbor(
                value["metric_characteristics"]
            )
        )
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
