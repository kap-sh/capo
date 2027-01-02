"""Generated from Smithy shape ``com.amazonaws.personalize#UpdateMetricAttributionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_personalize.types.arn
    import capo_personalize.types.metric_attributes
    import capo_personalize.types.metric_attributes_names_list
    import capo_personalize.types.metric_attribution_output


class UpdateMetricAttributionRequest(TypedDict, closed=True):
    add_metrics: NotRequired[
        "capo_personalize.types.metric_attributes.MetricAttributes"
    ]
    """<p>Add new metric attributes to the metric attribution.</p>"""
    remove_metrics: NotRequired[
        "capo_personalize.types.metric_attributes_names_list.MetricAttributesNamesList"
    ]
    """<p>Remove metric attributes from the metric attribution.</p>"""
    metrics_output_config: NotRequired[
        "capo_personalize.types.metric_attribution_output.MetricAttributionOutput"
    ]
    """<p>An output config for the metric attribution.</p>"""
    metric_attribution_arn: NotRequired["capo_personalize.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) for the metric attribution to update.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateMetricAttributionRequest) -> dict:
    out: dict = {}
    if "add_metrics" in value:
        import capo_personalize.types.metric_attributes

        out["addMetrics"] = (
            capo_personalize.types.metric_attributes._serialize_aws_json_1_1(
                value["add_metrics"]
            )
        )
    if "remove_metrics" in value:
        import capo_personalize.types.metric_attributes_names_list

        out["removeMetrics"] = (
            capo_personalize.types.metric_attributes_names_list._serialize_aws_json_1_1(
                value["remove_metrics"]
            )
        )
    if "metrics_output_config" in value:
        import capo_personalize.types.metric_attribution_output

        out["metricsOutputConfig"] = (
            capo_personalize.types.metric_attribution_output._serialize_aws_json_1_1(
                value["metrics_output_config"]
            )
        )
    if "metric_attribution_arn" in value:
        out["metricAttributionArn"] = value["metric_attribution_arn"]
    return out
