"""Generated from Smithy shape ``com.amazonaws.glue#MetricBasedObservation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.data_quality_metric_values
    import capo_glue.types.hash_string
    import capo_glue.types.name_string
    import capo_glue.types.new_rules


class MetricBasedObservation(TypedDict, closed=True):
    metric_name: NotRequired["capo_glue.types.name_string.NameString"]
    """<p>The name of the data quality metric used for generating the observation.</p>"""
    statistic_id: NotRequired["capo_glue.types.hash_string.HashString"]
    """<p>The Statistic ID.</p>"""
    metric_values: NotRequired[
        "capo_glue.types.data_quality_metric_values.DataQualityMetricValues"
    ]
    """<p>An object of type <code>DataQualityMetricValues</code> representing the analysis of the data quality metric value.</p>"""
    new_rules: NotRequired["capo_glue.types.new_rules.NewRules"]
    """<p>A list of new data quality rules generated as part of the observation based on the data quality metric value.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: MetricBasedObservation) -> dict:
    out: dict = {}
    if "metric_name" in value:
        out["MetricName"] = value["metric_name"]
    if "statistic_id" in value:
        out["StatisticId"] = value["statistic_id"]
    if "metric_values" in value:
        import capo_glue.types.data_quality_metric_values

        out["MetricValues"] = (
            capo_glue.types.data_quality_metric_values._serialize_aws_json_1_1(
                value["metric_values"]
            )
        )
    if "new_rules" in value:
        import capo_glue.types.new_rules

        out["NewRules"] = capo_glue.types.new_rules._serialize_aws_json_1_1(
            value["new_rules"]
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> MetricBasedObservation:
    out: MetricBasedObservation = {}  # type: ignore[typeddict-item]
    if data.get("MetricName") is not None:
        out["metric_name"] = data["MetricName"]
    if data.get("StatisticId") is not None:
        out["statistic_id"] = data["StatisticId"]
    if data.get("MetricValues") is not None:
        import capo_glue.types.data_quality_metric_values

        out["metric_values"] = (
            capo_glue.types.data_quality_metric_values._deserialize_aws_json_1_1(
                data["MetricValues"]
            )
        )
    if data.get("NewRules") is not None:
        import capo_glue.types.new_rules

        out["new_rules"] = capo_glue.types.new_rules._deserialize_aws_json_1_1(
            data["NewRules"]
        )
    return out
