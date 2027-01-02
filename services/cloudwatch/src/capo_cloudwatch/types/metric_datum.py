"""Generated from Smithy shape ``com.amazonaws.cloudwatch#MetricDatum``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch.types.counts
    import capo_cloudwatch.types.datapoint_value
    import capo_cloudwatch.types.dimensions
    import capo_cloudwatch.types.metric_name
    import capo_cloudwatch.types.standard_unit
    import capo_cloudwatch.types.statistic_set
    import capo_cloudwatch.types.storage_resolution
    import capo_cloudwatch.types.timestamp
    import capo_cloudwatch.types.values


class MetricDatum(TypedDict, closed=True):
    metric_name: NotRequired["capo_cloudwatch.types.metric_name.MetricName"]
    """<p>The name of the metric.</p>"""
    dimensions: NotRequired["capo_cloudwatch.types.dimensions.Dimensions"]
    """<p>The dimensions associated with the metric. </p>"""
    timestamp: NotRequired["capo_cloudwatch.types.timestamp.Timestamp"]
    """<p>The time the metric data was received, expressed as the number of milliseconds since Jan 1, 1970 00:00:00 UTC.</p>"""
    value: NotRequired["capo_cloudwatch.types.datapoint_value.DatapointValue"]
    """<p>The value for the metric.</p> <p>Although the parameter accepts numbers of type Double, CloudWatch rejects values that are either too small or too large. Values must be in the range of -2^360 to 2^360. In addition, special values (for example, NaN, +Infinity, -Infinity) are not supported.</p>"""
    statistic_values: NotRequired["capo_cloudwatch.types.statistic_set.StatisticSet"]
    """<p>The statistical values for the metric.</p>"""
    values: NotRequired["capo_cloudwatch.types.values.Values"]
    """<p>Array of numbers representing the values for the metric during the period. Each unique value is listed just once in this array, and the corresponding number in the <code>Counts</code> array specifies the number of times that value occurred during the period. You can include up to 150 unique values in each <code>PutMetricData</code> action that specifies a <code>Values</code> array.</p> <p>Although the <code>Values</code> array accepts numbers of type <code>Double</code>, CloudWatch rejects values that are either too small or too large. Values must be in the range of -2^360 to 2^360. In addition, special values (for example, NaN, +Infinity, -Infinity) are not supported.</p>"""
    counts: NotRequired["capo_cloudwatch.types.counts.Counts"]
    """<p>Array of numbers that is used along with the <code>Values</code> array. Each number in the <code>Count</code> array is the number of times the corresponding value in the <code>Values</code> array occurred during the period. </p> <p>If you omit the <code>Counts</code> array, the default of 1 is used as the value for each count. If you include a <code>Counts</code> array, it must include the same amount of values as the <code>Values</code> array.</p>"""
    unit: NotRequired["capo_cloudwatch.types.standard_unit.StandardUnit"]
    """<p>When you are using a <code>Put</code> operation, this defines what unit you want to use when storing the metric.</p> <p>In a <code>Get</code> operation, this displays the unit that is used for the metric.</p>"""
    storage_resolution: NotRequired[
        "capo_cloudwatch.types.storage_resolution.StorageResolution"
    ]
    """<p>Valid values are 1 and 60. Setting this to 1 specifies this metric as a high-resolution metric, so that CloudWatch stores the metric with sub-minute resolution down to one second. Setting this to 60 specifies this metric as a regular-resolution metric, which CloudWatch stores at 1-minute resolution. Currently, high resolution is available only for custom metrics. For more information about high-resolution metrics, see <a href="https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/publishingMetrics.html#high-resolution-metrics">High-Resolution Metrics</a> in the <i>Amazon CloudWatch User Guide</i>. </p> <p>This field is optional, if you do not specify it the default of 60 is used.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: MetricDatum) -> dict:
    out: dict = {}
    if "metric_name" in value:
        out["MetricName"] = value["metric_name"]
    if "dimensions" in value:
        import capo_cloudwatch.types.dimensions

        out["Dimensions"] = capo_cloudwatch.types.dimensions._serialize_aws_json_1_0(
            value["dimensions"]
        )
    if "timestamp" in value:
        import capo_cloudwatch.types.timestamp

        out["Timestamp"] = capo_cloudwatch.types.timestamp._serialize_aws_json_1_0(
            value["timestamp"]
        )
    if "value" in value:
        out["Value"] = (
            "NaN"
            if value["value"] != value["value"]
            else "Infinity"
            if value["value"] == float("inf")
            else "-Infinity"
            if value["value"] == float("-inf")
            else value["value"]
        )
    if "statistic_values" in value:
        import capo_cloudwatch.types.statistic_set

        out["StatisticValues"] = (
            capo_cloudwatch.types.statistic_set._serialize_aws_json_1_0(
                value["statistic_values"]
            )
        )
    if "values" in value:
        import capo_cloudwatch.types.values

        out["Values"] = capo_cloudwatch.types.values._serialize_aws_json_1_0(
            value["values"]
        )
    if "counts" in value:
        import capo_cloudwatch.types.counts

        out["Counts"] = capo_cloudwatch.types.counts._serialize_aws_json_1_0(
            value["counts"]
        )
    if "unit" in value:
        import capo_cloudwatch.types.standard_unit

        out["Unit"] = capo_cloudwatch.types.standard_unit._serialize_aws_json_1_0(
            value["unit"]
        )
    if "storage_resolution" in value:
        out["StorageResolution"] = value["storage_resolution"]
    return out


# --- awsQuery ser/de ---
def _serialize_query(
    value: MetricDatum, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "metric_name" in value:
        pairs.append((f"{key_prefix}MetricName", str(value["metric_name"])))
    if "dimensions" in value:
        import capo_cloudwatch.types.dimensions

        capo_cloudwatch.types.dimensions._serialize_query(
            value["dimensions"], pairs, f"{key_prefix}Dimensions"
        )
    if "timestamp" in value:
        import capo_cloudwatch.types.timestamp

        capo_cloudwatch.types.timestamp._serialize_query(
            value["timestamp"], pairs, f"{key_prefix}Timestamp"
        )
    if "value" in value:
        pairs.append(
            (
                f"{key_prefix}Value",
                (
                    "NaN"
                    if value["value"] != value["value"]
                    else "Infinity"
                    if value["value"] == float("inf")
                    else "-Infinity"
                    if value["value"] == float("-inf")
                    else str(value["value"])
                ),
            )
        )
    if "statistic_values" in value:
        import capo_cloudwatch.types.statistic_set

        capo_cloudwatch.types.statistic_set._serialize_query(
            value["statistic_values"], pairs, f"{key_prefix}StatisticValues"
        )
    if "values" in value:
        import capo_cloudwatch.types.values

        capo_cloudwatch.types.values._serialize_query(
            value["values"], pairs, f"{key_prefix}Values"
        )
    if "counts" in value:
        import capo_cloudwatch.types.counts

        capo_cloudwatch.types.counts._serialize_query(
            value["counts"], pairs, f"{key_prefix}Counts"
        )
    if "unit" in value:
        import capo_cloudwatch.types.standard_unit

        capo_cloudwatch.types.standard_unit._serialize_query(
            value["unit"], pairs, f"{key_prefix}Unit"
        )
    if "storage_resolution" in value:
        pairs.append(
            (f"{key_prefix}StorageResolution", str(value["storage_resolution"]))
        )


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: MetricDatum) -> dict:
    out: dict = {}
    if "metric_name" in value:
        out["MetricName"] = value["metric_name"]
    if "dimensions" in value:
        import capo_cloudwatch.types.dimensions

        out["Dimensions"] = capo_cloudwatch.types.dimensions._serialize_cbor(
            value["dimensions"]
        )
    if "timestamp" in value:
        import capo_cloudwatch.types.timestamp

        out["Timestamp"] = capo_cloudwatch.types.timestamp._serialize_cbor(
            value["timestamp"]
        )
    if "value" in value:
        out["Value"] = value["value"]
    if "statistic_values" in value:
        import capo_cloudwatch.types.statistic_set

        out["StatisticValues"] = capo_cloudwatch.types.statistic_set._serialize_cbor(
            value["statistic_values"]
        )
    if "values" in value:
        import capo_cloudwatch.types.values

        out["Values"] = capo_cloudwatch.types.values._serialize_cbor(value["values"])
    if "counts" in value:
        import capo_cloudwatch.types.counts

        out["Counts"] = capo_cloudwatch.types.counts._serialize_cbor(value["counts"])
    if "unit" in value:
        import capo_cloudwatch.types.standard_unit

        out["Unit"] = capo_cloudwatch.types.standard_unit._serialize_cbor(value["unit"])
    if "storage_resolution" in value:
        out["StorageResolution"] = value["storage_resolution"]
    return out
