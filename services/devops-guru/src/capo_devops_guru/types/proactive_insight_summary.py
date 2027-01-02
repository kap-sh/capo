"""Generated from Smithy shape ``com.amazonaws.devopsguru#ProactiveInsightSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_guru.types.associated_resource_arns
    import capo_devops_guru.types.insight_id
    import capo_devops_guru.types.insight_name
    import capo_devops_guru.types.insight_severity
    import capo_devops_guru.types.insight_status
    import capo_devops_guru.types.insight_time_range
    import capo_devops_guru.types.prediction_time_range
    import capo_devops_guru.types.resource_collection
    import capo_devops_guru.types.service_collection


class ProactiveInsightSummary(TypedDict, closed=True):
    id: NotRequired["capo_devops_guru.types.insight_id.InsightId"]
    """<p>The ID of the proactive insight. </p>"""
    name: NotRequired["capo_devops_guru.types.insight_name.InsightName"]
    """<p>The name of the proactive insight. </p>"""
    severity: NotRequired["capo_devops_guru.types.insight_severity.InsightSeverity"]
    """<p>The severity of the insight. For more information, see <a href="https://docs.aws.amazon.com/devops-guru/latest/userguide/working-with-insights.html#understanding-insights-severities">Understanding insight severities</a> in the <i>Amazon DevOps Guru User Guide</i>.</p>"""
    status: NotRequired["capo_devops_guru.types.insight_status.InsightStatus"]
    """<p>The status of the proactive insight. </p>"""
    insight_time_range: NotRequired[
        "capo_devops_guru.types.insight_time_range.InsightTimeRange"
    ]
    prediction_time_range: NotRequired[
        "capo_devops_guru.types.prediction_time_range.PredictionTimeRange"
    ]
    resource_collection: NotRequired[
        "capo_devops_guru.types.resource_collection.ResourceCollection"
    ]
    service_collection: NotRequired[
        "capo_devops_guru.types.service_collection.ServiceCollection"
    ]
    """<p>A collection of the names of Amazon Web Services services.</p>"""
    associated_resource_arns: NotRequired[
        "capo_devops_guru.types.associated_resource_arns.AssociatedResourceArns"
    ]
    """<p>The Amazon Resource Names (ARNs) of the Amazon Web Services resources that generated this insight.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ProactiveInsightSummary:
    out: ProactiveInsightSummary = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Severity") is not None:
        import capo_devops_guru.types.insight_severity

        out["severity"] = capo_devops_guru.types.insight_severity._deserialize_json(
            data["Severity"]
        )
    if data.get("Status") is not None:
        import capo_devops_guru.types.insight_status

        out["status"] = capo_devops_guru.types.insight_status._deserialize_json(
            data["Status"]
        )
    if data.get("InsightTimeRange") is not None:
        import capo_devops_guru.types.insight_time_range

        out["insight_time_range"] = (
            capo_devops_guru.types.insight_time_range._deserialize_json(
                data["InsightTimeRange"]
            )
        )
    if data.get("PredictionTimeRange") is not None:
        import capo_devops_guru.types.prediction_time_range

        out["prediction_time_range"] = (
            capo_devops_guru.types.prediction_time_range._deserialize_json(
                data["PredictionTimeRange"]
            )
        )
    if data.get("ResourceCollection") is not None:
        import capo_devops_guru.types.resource_collection

        out["resource_collection"] = (
            capo_devops_guru.types.resource_collection._deserialize_json(
                data["ResourceCollection"]
            )
        )
    if data.get("ServiceCollection") is not None:
        import capo_devops_guru.types.service_collection

        out["service_collection"] = (
            capo_devops_guru.types.service_collection._deserialize_json(
                data["ServiceCollection"]
            )
        )
    if data.get("AssociatedResourceArns") is not None:
        import capo_devops_guru.types.associated_resource_arns

        out["associated_resource_arns"] = (
            capo_devops_guru.types.associated_resource_arns._deserialize_json(
                data["AssociatedResourceArns"]
            )
        )
    return out
