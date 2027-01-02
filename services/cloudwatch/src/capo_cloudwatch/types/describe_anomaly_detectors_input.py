"""Generated from Smithy shape ``com.amazonaws.cloudwatch#DescribeAnomalyDetectorsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch.types.anomaly_detector_ids
    import capo_cloudwatch.types.anomaly_detector_types
    import capo_cloudwatch.types.dimensions
    import capo_cloudwatch.types.max_returned_results_count
    import capo_cloudwatch.types.metric_name
    import capo_cloudwatch.types.namespace
    import capo_cloudwatch.types.next_token


class DescribeAnomalyDetectorsInput(TypedDict, closed=True):
    anomaly_detector_ids: NotRequired[
        "capo_cloudwatch.types.anomaly_detector_ids.AnomalyDetectorIds"
    ]
    """<p>Specifies the unique identifiers of the anomaly detectors to describe. You can specify up to 50 identifiers. If you specify this parameter, you cannot also specify the <code>Namespace</code>, <code>MetricName</code>, <code>Dimensions</code>, or <code>AnomalyDetectorTypes</code> metric filters.</p>"""
    next_token: NotRequired["capo_cloudwatch.types.next_token.NextToken"]
    """<p>Use the token returned by the previous operation to request the next page of results.</p>"""
    max_results: NotRequired[
        "capo_cloudwatch.types.max_returned_results_count.MaxReturnedResultsCount"
    ]
    """<p>The maximum number of results to return in one operation. The maximum value that you can specify is 100.</p> <p>To retrieve the remaining results, make another call with the returned <code>NextToken</code> value. </p>"""
    namespace: NotRequired["capo_cloudwatch.types.namespace.Namespace"]
    """<p>Limits the results to only the anomaly detection models that are associated with the specified namespace.</p>"""
    metric_name: NotRequired["capo_cloudwatch.types.metric_name.MetricName"]
    """<p>Limits the results to only the anomaly detection models that are associated with the specified metric name. If there are multiple metrics with this name in different namespaces that have anomaly detection models, they're all returned.</p>"""
    dimensions: NotRequired["capo_cloudwatch.types.dimensions.Dimensions"]
    """<p>Limits the results to only the anomaly detection models that are associated with the specified metric dimensions. If there are multiple metrics that have these dimensions and have anomaly detection models associated, they're all returned.</p>"""
    anomaly_detector_types: NotRequired[
        "capo_cloudwatch.types.anomaly_detector_types.AnomalyDetectorTypes"
    ]
    """<p>The anomaly detector types to request when using <code>DescribeAnomalyDetectorsInput</code>. If empty, defaults to <code>SINGLE_METRIC</code>.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DescribeAnomalyDetectorsInput) -> dict:
    out: dict = {}
    if "anomaly_detector_ids" in value:
        import capo_cloudwatch.types.anomaly_detector_ids

        out["AnomalyDetectorIds"] = (
            capo_cloudwatch.types.anomaly_detector_ids._serialize_aws_json_1_0(
                value["anomaly_detector_ids"]
            )
        )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "namespace" in value:
        out["Namespace"] = value["namespace"]
    if "metric_name" in value:
        out["MetricName"] = value["metric_name"]
    if "dimensions" in value:
        import capo_cloudwatch.types.dimensions

        out["Dimensions"] = capo_cloudwatch.types.dimensions._serialize_aws_json_1_0(
            value["dimensions"]
        )
    if "anomaly_detector_types" in value:
        import capo_cloudwatch.types.anomaly_detector_types

        out["AnomalyDetectorTypes"] = (
            capo_cloudwatch.types.anomaly_detector_types._serialize_aws_json_1_0(
                value["anomaly_detector_types"]
            )
        )
    return out


# --- awsQuery ser/de ---
def _serialize_query(
    value: DescribeAnomalyDetectorsInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "anomaly_detector_ids" in value:
        import capo_cloudwatch.types.anomaly_detector_ids

        capo_cloudwatch.types.anomaly_detector_ids._serialize_query(
            value["anomaly_detector_ids"], pairs, f"{key_prefix}AnomalyDetectorIds"
        )
    if "next_token" in value:
        pairs.append((f"{key_prefix}NextToken", str(value["next_token"])))
    if "max_results" in value:
        pairs.append((f"{key_prefix}MaxResults", str(value["max_results"])))
    if "namespace" in value:
        pairs.append((f"{key_prefix}Namespace", str(value["namespace"])))
    if "metric_name" in value:
        pairs.append((f"{key_prefix}MetricName", str(value["metric_name"])))
    if "dimensions" in value:
        import capo_cloudwatch.types.dimensions

        capo_cloudwatch.types.dimensions._serialize_query(
            value["dimensions"], pairs, f"{key_prefix}Dimensions"
        )
    if "anomaly_detector_types" in value:
        import capo_cloudwatch.types.anomaly_detector_types

        capo_cloudwatch.types.anomaly_detector_types._serialize_query(
            value["anomaly_detector_types"], pairs, f"{key_prefix}AnomalyDetectorTypes"
        )


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DescribeAnomalyDetectorsInput) -> dict:
    out: dict = {}
    if "anomaly_detector_ids" in value:
        import capo_cloudwatch.types.anomaly_detector_ids

        out["AnomalyDetectorIds"] = (
            capo_cloudwatch.types.anomaly_detector_ids._serialize_cbor(
                value["anomaly_detector_ids"]
            )
        )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "namespace" in value:
        out["Namespace"] = value["namespace"]
    if "metric_name" in value:
        out["MetricName"] = value["metric_name"]
    if "dimensions" in value:
        import capo_cloudwatch.types.dimensions

        out["Dimensions"] = capo_cloudwatch.types.dimensions._serialize_cbor(
            value["dimensions"]
        )
    if "anomaly_detector_types" in value:
        import capo_cloudwatch.types.anomaly_detector_types

        out["AnomalyDetectorTypes"] = (
            capo_cloudwatch.types.anomaly_detector_types._serialize_cbor(
                value["anomaly_detector_types"]
            )
        )
    return out
