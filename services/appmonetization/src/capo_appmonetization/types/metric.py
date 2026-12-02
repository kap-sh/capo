"""Generated from Smithy shape ``com.amazonaws.appmonetization#Metric``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_appmonetization.errors import DeserializationError

if TYPE_CHECKING:
    import capo_appmonetization.types.app_id
    import capo_appmonetization.types.metric_definition
    import capo_appmonetization.types.metric_description
    import capo_appmonetization.types.metric_display_name
    import capo_appmonetization.types.metric_id
    import capo_appmonetization.types.plan_stage
    import capo_appmonetization.types.resource_arn
    import capo_appmonetization.types.source_event_type
    import capo_appmonetization.types.unit_name


class Metric(TypedDict, closed=True):
    app_id: "capo_appmonetization.types.app_id.AppId"
    """The ID of the app the metric belongs to."""
    metric_id: "capo_appmonetization.types.metric_id.MetricId"
    """The ID of the metric. We assign this value when you create the metric; it is unique within the app. Treat it as opaque."""
    name: "capo_appmonetization.types.metric_display_name.MetricDisplayName"
    """A human-readable display name for the metric."""
    description: "capo_appmonetization.types.metric_description.MetricDescription"
    """A description of what the metric measures."""
    event_type: "capo_appmonetization.types.source_event_type.SourceEventType"
    """The event type this metric aggregates."""
    unit_name: "capo_appmonetization.types.unit_name.UnitName"
    """The unit of measure for the metric."""
    definition: "capo_appmonetization.types.metric_definition.MetricDefinition"
    """The aggregation definition: filters, aggregation function, grouping, and period."""
    arn: NotRequired["capo_appmonetization.types.resource_arn.ResourceArn"]
    """The Amazon Resource Name (ARN) of the metric. Output only."""
    stage: NotRequired["capo_appmonetization.types.plan_stage.PlanStage"]
    """The offering stage this metric was read from: DRAFT or PUBLISHED. Present on metric reads; absent on write responses."""


# --- restJson1 ser/de ---
def serialize_json(value: Metric) -> dict:
    out: dict = {}
    out["appId"] = value["app_id"]
    out["metricId"] = value["metric_id"]
    out["name"] = value["name"]
    out["description"] = value["description"]
    out["eventType"] = value["event_type"]
    out["unitName"] = value["unit_name"]
    import capo_appmonetization.types.metric_definition

    out["definition"] = capo_appmonetization.types.metric_definition.serialize_json(
        value["definition"]
    )
    if "arn" in value:
        out["arn"] = value["arn"]
    if "stage" in value:
        import capo_appmonetization.types.plan_stage

        out["stage"] = capo_appmonetization.types.plan_stage.serialize_json(
            value["stage"]
        )
    return out


def deserialize_json(data: dict) -> Metric:
    out: Metric = {}  # type: ignore[typeddict-item]
    if data.get("appId") is not None:
        out["app_id"] = data["appId"]
    else:
        out["app_id"] = ""
    if data.get("metricId") is not None:
        out["metric_id"] = data["metricId"]
    else:
        out["metric_id"] = ""
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("description") is not None:
        out["description"] = data["description"]
    else:
        out["description"] = ""
    if data.get("eventType") is not None:
        out["event_type"] = data["eventType"]
    else:
        out["event_type"] = ""
    if data.get("unitName") is not None:
        out["unit_name"] = data["unitName"]
    else:
        out["unit_name"] = ""
    if data.get("definition") is not None:
        import capo_appmonetization.types.metric_definition

        out["definition"] = (
            capo_appmonetization.types.metric_definition.deserialize_json(
                data["definition"]
            )
        )
    else:
        raise DeserializationError("Metric.definition required")
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("stage") is not None:
        import capo_appmonetization.types.plan_stage

        out["stage"] = capo_appmonetization.types.plan_stage.deserialize_json(
            data["stage"]
        )
    return out
