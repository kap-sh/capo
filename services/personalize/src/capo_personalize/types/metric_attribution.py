"""Generated from Smithy shape ``com.amazonaws.personalize#MetricAttribution``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_personalize.types.arn
    import capo_personalize.types.date
    import capo_personalize.types.failure_reason
    import capo_personalize.types.metric_attribution_output
    import capo_personalize.types.name
    import capo_personalize.types.status


class MetricAttribution(TypedDict, closed=True):
    name: NotRequired["capo_personalize.types.name.Name"]
    """<p>The metric attribution's name.</p>"""
    metric_attribution_arn: NotRequired["capo_personalize.types.arn.Arn"]
    """<p>The metric attribution's Amazon Resource Name (ARN).</p>"""
    dataset_group_arn: NotRequired["capo_personalize.types.arn.Arn"]
    """<p>The metric attribution's dataset group Amazon Resource Name (ARN).</p>"""
    metrics_output_config: NotRequired[
        "capo_personalize.types.metric_attribution_output.MetricAttributionOutput"
    ]
    """<p>The metric attribution's output configuration.</p>"""
    status: NotRequired["capo_personalize.types.status.Status"]
    """<p>The metric attribution's status.</p>"""
    creation_date_time: NotRequired["capo_personalize.types.date.Date"]
    """<p>The metric attribution's creation date time.</p>"""
    last_updated_date_time: NotRequired["capo_personalize.types.date.Date"]
    """<p>The metric attribution's last updated date time.</p>"""
    failure_reason: NotRequired["capo_personalize.types.failure_reason.FailureReason"]
    """<p>The metric attribution's failure reason.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> MetricAttribution:
    out: MetricAttribution = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("metricAttributionArn") is not None:
        out["metric_attribution_arn"] = data["metricAttributionArn"]
    if data.get("datasetGroupArn") is not None:
        out["dataset_group_arn"] = data["datasetGroupArn"]
    if data.get("metricsOutputConfig") is not None:
        import capo_personalize.types.metric_attribution_output

        out["metrics_output_config"] = (
            capo_personalize.types.metric_attribution_output._deserialize_aws_json_1_1(
                data["metricsOutputConfig"]
            )
        )
    if data.get("status") is not None:
        out["status"] = data["status"]
    if data.get("creationDateTime") is not None:
        import capo_personalize.types.date

        out["creation_date_time"] = (
            capo_personalize.types.date._deserialize_aws_json_1_1(
                data["creationDateTime"]
            )
        )
    if data.get("lastUpdatedDateTime") is not None:
        import capo_personalize.types.date

        out["last_updated_date_time"] = (
            capo_personalize.types.date._deserialize_aws_json_1_1(
                data["lastUpdatedDateTime"]
            )
        )
    if data.get("failureReason") is not None:
        out["failure_reason"] = data["failureReason"]
    return out
