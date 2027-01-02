"""Generated from Smithy shape ``com.amazonaws.cloudwatch#AnomalyDetector``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudwatch._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudwatch.types.anomaly_detector_configuration
    import capo_cloudwatch.types.anomaly_detector_id
    import capo_cloudwatch.types.anomaly_detector_metric_stat
    import capo_cloudwatch.types.anomaly_detector_state_value
    import capo_cloudwatch.types.dimensions
    import capo_cloudwatch.types.metric_characteristics
    import capo_cloudwatch.types.metric_math_anomaly_detector
    import capo_cloudwatch.types.metric_name
    import capo_cloudwatch.types.namespace
    import capo_cloudwatch.types.single_metric_anomaly_detector


class AnomalyDetector(TypedDict, closed=True):
    anomaly_detector_id: NotRequired[
        "capo_cloudwatch.types.anomaly_detector_id.AnomalyDetectorId"
    ]
    """<p>The unique identifier of the anomaly detector.</p> <note> <p>The identifier does not restrict access to a specific anomaly detector in an IAM policy. Permissions for anomaly detector operations apply to all anomaly detectors in the account.</p> </note>"""
    namespace: NotRequired["capo_cloudwatch.types.namespace.Namespace"]
    """<p>The namespace of the metric associated with the anomaly detection model.</p>"""
    metric_name: NotRequired["capo_cloudwatch.types.metric_name.MetricName"]
    """<p>The name of the metric associated with the anomaly detection model.</p>"""
    dimensions: NotRequired["capo_cloudwatch.types.dimensions.Dimensions"]
    """<p>The metric dimensions associated with the anomaly detection model.</p>"""
    stat: NotRequired[
        "capo_cloudwatch.types.anomaly_detector_metric_stat.AnomalyDetectorMetricStat"
    ]
    """<p>The statistic associated with the anomaly detection model.</p>"""
    configuration: NotRequired[
        "capo_cloudwatch.types.anomaly_detector_configuration.AnomalyDetectorConfiguration"
    ]
    """<p>The configuration specifies details about how the anomaly detection model is to be trained, including time ranges to exclude from use for training the model, and the time zone to use for the metric.</p>"""
    state_value: NotRequired[
        "capo_cloudwatch.types.anomaly_detector_state_value.AnomalyDetectorStateValue"
    ]
    """<p>The current status of the anomaly detector's training.</p>"""
    metric_characteristics: NotRequired[
        "capo_cloudwatch.types.metric_characteristics.MetricCharacteristics"
    ]
    """<p>This object includes parameters that you can use to provide information about your metric to CloudWatch to help it build more accurate anomaly detection models. Currently, it includes the <code>PeriodicSpikes</code> parameter.</p>"""
    single_metric_anomaly_detector: NotRequired[
        "capo_cloudwatch.types.single_metric_anomaly_detector.SingleMetricAnomalyDetector"
    ]
    """<p>The CloudWatch metric and statistic for this anomaly detector.</p>"""
    metric_math_anomaly_detector: NotRequired[
        "capo_cloudwatch.types.metric_math_anomaly_detector.MetricMathAnomalyDetector"
    ]
    """<p>The CloudWatch metric math expression for this anomaly detector.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> AnomalyDetector:
    out: AnomalyDetector = {}  # type: ignore[typeddict-item]
    if data.get("AnomalyDetectorId") is not None:
        out["anomaly_detector_id"] = data["AnomalyDetectorId"]
    if data.get("Namespace") is not None:
        out["namespace"] = data["Namespace"]
    if data.get("MetricName") is not None:
        out["metric_name"] = data["MetricName"]
    if data.get("Dimensions") is not None:
        import capo_cloudwatch.types.dimensions

        out["dimensions"] = capo_cloudwatch.types.dimensions._deserialize_aws_json_1_0(
            data["Dimensions"]
        )
    if data.get("Stat") is not None:
        out["stat"] = data["Stat"]
    if data.get("Configuration") is not None:
        import capo_cloudwatch.types.anomaly_detector_configuration

        out["configuration"] = (
            capo_cloudwatch.types.anomaly_detector_configuration._deserialize_aws_json_1_0(
                data["Configuration"]
            )
        )
    if data.get("StateValue") is not None:
        import capo_cloudwatch.types.anomaly_detector_state_value

        out["state_value"] = (
            capo_cloudwatch.types.anomaly_detector_state_value._deserialize_aws_json_1_0(
                data["StateValue"]
            )
        )
    if data.get("MetricCharacteristics") is not None:
        import capo_cloudwatch.types.metric_characteristics

        out["metric_characteristics"] = (
            capo_cloudwatch.types.metric_characteristics._deserialize_aws_json_1_0(
                data["MetricCharacteristics"]
            )
        )
    if data.get("SingleMetricAnomalyDetector") is not None:
        import capo_cloudwatch.types.single_metric_anomaly_detector

        out["single_metric_anomaly_detector"] = (
            capo_cloudwatch.types.single_metric_anomaly_detector._deserialize_aws_json_1_0(
                data["SingleMetricAnomalyDetector"]
            )
        )
    if data.get("MetricMathAnomalyDetector") is not None:
        import capo_cloudwatch.types.metric_math_anomaly_detector

        out["metric_math_anomaly_detector"] = (
            capo_cloudwatch.types.metric_math_anomaly_detector._deserialize_aws_json_1_0(
                data["MetricMathAnomalyDetector"]
            )
        )
    return out


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> AnomalyDetector:
    out: AnomalyDetector = {}  # type: ignore[typeddict-item]
    child_anomaly_detector_id = el.find("AnomalyDetectorId")
    if child_anomaly_detector_id is not None:
        out["anomaly_detector_id"] = str(child_anomaly_detector_id.text or "")
    child_namespace = el.find("Namespace")
    if child_namespace is not None:
        out["namespace"] = str(child_namespace.text or "")
    child_metric_name = el.find("MetricName")
    if child_metric_name is not None:
        out["metric_name"] = str(child_metric_name.text or "")
    child_dimensions = el.find("Dimensions")
    if child_dimensions is not None:
        import capo_cloudwatch.types.dimensions

        out["dimensions"] = capo_cloudwatch.types.dimensions._deserialize_query(
            child_dimensions
        )
    child_stat = el.find("Stat")
    if child_stat is not None:
        out["stat"] = str(child_stat.text or "")
    child_configuration = el.find("Configuration")
    if child_configuration is not None:
        import capo_cloudwatch.types.anomaly_detector_configuration

        out["configuration"] = (
            capo_cloudwatch.types.anomaly_detector_configuration._deserialize_query(
                child_configuration
            )
        )
    child_state_value = el.find("StateValue")
    if child_state_value is not None:
        import capo_cloudwatch.types.anomaly_detector_state_value

        out["state_value"] = (
            capo_cloudwatch.types.anomaly_detector_state_value._deserialize_query(
                child_state_value
            )
        )
    child_metric_characteristics = el.find("MetricCharacteristics")
    if child_metric_characteristics is not None:
        import capo_cloudwatch.types.metric_characteristics

        out["metric_characteristics"] = (
            capo_cloudwatch.types.metric_characteristics._deserialize_query(
                child_metric_characteristics
            )
        )
    child_single_metric_anomaly_detector = el.find("SingleMetricAnomalyDetector")
    if child_single_metric_anomaly_detector is not None:
        import capo_cloudwatch.types.single_metric_anomaly_detector

        out["single_metric_anomaly_detector"] = (
            capo_cloudwatch.types.single_metric_anomaly_detector._deserialize_query(
                child_single_metric_anomaly_detector
            )
        )
    child_metric_math_anomaly_detector = el.find("MetricMathAnomalyDetector")
    if child_metric_math_anomaly_detector is not None:
        import capo_cloudwatch.types.metric_math_anomaly_detector

        out["metric_math_anomaly_detector"] = (
            capo_cloudwatch.types.metric_math_anomaly_detector._deserialize_query(
                child_metric_math_anomaly_detector
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> AnomalyDetector:
    out: AnomalyDetector = {}  # type: ignore[typeddict-item]
    if data.get("AnomalyDetectorId") is not None:
        out["anomaly_detector_id"] = data["AnomalyDetectorId"]
    if data.get("Namespace") is not None:
        out["namespace"] = data["Namespace"]
    if data.get("MetricName") is not None:
        out["metric_name"] = data["MetricName"]
    if data.get("Dimensions") is not None:
        import capo_cloudwatch.types.dimensions

        out["dimensions"] = capo_cloudwatch.types.dimensions._deserialize_cbor(
            data["Dimensions"]
        )
    if data.get("Stat") is not None:
        out["stat"] = data["Stat"]
    if data.get("Configuration") is not None:
        import capo_cloudwatch.types.anomaly_detector_configuration

        out["configuration"] = (
            capo_cloudwatch.types.anomaly_detector_configuration._deserialize_cbor(
                data["Configuration"]
            )
        )
    if data.get("StateValue") is not None:
        import capo_cloudwatch.types.anomaly_detector_state_value

        out["state_value"] = (
            capo_cloudwatch.types.anomaly_detector_state_value._deserialize_cbor(
                data["StateValue"]
            )
        )
    if data.get("MetricCharacteristics") is not None:
        import capo_cloudwatch.types.metric_characteristics

        out["metric_characteristics"] = (
            capo_cloudwatch.types.metric_characteristics._deserialize_cbor(
                data["MetricCharacteristics"]
            )
        )
    if data.get("SingleMetricAnomalyDetector") is not None:
        import capo_cloudwatch.types.single_metric_anomaly_detector

        out["single_metric_anomaly_detector"] = (
            capo_cloudwatch.types.single_metric_anomaly_detector._deserialize_cbor(
                data["SingleMetricAnomalyDetector"]
            )
        )
    if data.get("MetricMathAnomalyDetector") is not None:
        import capo_cloudwatch.types.metric_math_anomaly_detector

        out["metric_math_anomaly_detector"] = (
            capo_cloudwatch.types.metric_math_anomaly_detector._deserialize_cbor(
                data["MetricMathAnomalyDetector"]
            )
        )
    return out
