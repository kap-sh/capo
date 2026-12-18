"""Generated from Smithy shape ``com.amazonaws.appmonetization#UpdateMetricRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.app_id
    import capo_appmonetization.types.metric_definition
    import capo_appmonetization.types.metric_description
    import capo_appmonetization.types.metric_display_name
    import capo_appmonetization.types.metric_id
    import capo_appmonetization.types.source_event_type
    import capo_appmonetization.types.unit_name


class UpdateMetricRequest(TypedDict, closed=True):
    app_id: "capo_appmonetization.types.app_id.AppId"
    """The ID of the app."""
    metric_id: "capo_appmonetization.types.metric_id.MetricId"
    """The ID of the metric to update."""
    name: NotRequired[
        "capo_appmonetization.types.metric_display_name.MetricDisplayName"
    ]
    """A human-readable display name for the metric."""
    description: NotRequired[
        "capo_appmonetization.types.metric_description.MetricDescription"
    ]
    """A description of what the metric measures."""
    event_type: NotRequired[
        "capo_appmonetization.types.source_event_type.SourceEventType"
    ]
    """The event type this metric aggregates."""
    unit_name: NotRequired["capo_appmonetization.types.unit_name.UnitName"]
    """The unit of measure for the metric (for example, "requests"), in lowercase snake_case."""
    definition: NotRequired[
        "capo_appmonetization.types.metric_definition.MetricDefinition"
    ]
    """The aggregation definition: filters, aggregation function, grouping, and period."""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateMetricRequest) -> dict:
    out: dict = {}
    if "name" in value:
        out["name"] = value["name"]
    if "description" in value:
        out["description"] = value["description"]
    if "event_type" in value:
        out["eventType"] = value["event_type"]
    if "unit_name" in value:
        out["unitName"] = value["unit_name"]
    if "definition" in value:
        import capo_appmonetization.types.metric_definition

        out["definition"] = capo_appmonetization.types.metric_definition.serialize_json(
            value["definition"]
        )
    return out


def deserialize_json(data: dict) -> UpdateMetricRequest:
    out: UpdateMetricRequest = {}  # type: ignore[typeddict-item]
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
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("eventType") is not None:
        out["event_type"] = data["eventType"]
    if data.get("unitName") is not None:
        out["unit_name"] = data["unitName"]
    if data.get("definition") is not None:
        import capo_appmonetization.types.metric_definition

        out["definition"] = (
            capo_appmonetization.types.metric_definition.deserialize_json(
                data["definition"]
            )
        )
    return out
