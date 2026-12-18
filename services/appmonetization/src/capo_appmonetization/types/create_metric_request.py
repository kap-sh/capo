"""Generated from Smithy shape ``com.amazonaws.appmonetization#CreateMetricRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_appmonetization.errors import DeserializationError

if TYPE_CHECKING:
    import capo_appmonetization.types.app_id
    import capo_appmonetization.types.client_token
    import capo_appmonetization.types.metric_definition
    import capo_appmonetization.types.metric_description
    import capo_appmonetization.types.metric_display_name
    import capo_appmonetization.types.source_event_type
    import capo_appmonetization.types.tag_map
    import capo_appmonetization.types.unit_name


class CreateMetricRequest(TypedDict, closed=True):
    app_id: "capo_appmonetization.types.app_id.AppId"
    """The ID of the app the metric belongs to."""
    name: "capo_appmonetization.types.metric_display_name.MetricDisplayName"
    """A human-readable display name for the metric (for example, `Riddles Solved`)."""
    description: "capo_appmonetization.types.metric_description.MetricDescription"
    """A description of what the metric measures."""
    event_type: "capo_appmonetization.types.source_event_type.SourceEventType"
    """The event type this metric aggregates. Must match the eventType sent on PutEvent."""
    unit_name: "capo_appmonetization.types.unit_name.UnitName"
    """The unit of measure for the metric (for example, "requests" or "tokens")."""
    definition: "capo_appmonetization.types.metric_definition.MetricDefinition"
    """The aggregation definition: filters, aggregation function, grouping, and period."""
    client_token: NotRequired["capo_appmonetization.types.client_token.ClientToken"]
    """A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token matches a previous request, the service ignores the request but does not return an error."""
    tags: NotRequired["capo_appmonetization.types.tag_map.TagMap"]
    """Optional tags to add to the metric when it is created. Tagging on create also requires permission for appmonetization:TagResource."""


# --- restJson1 ser/de ---
def serialize_json(value: CreateMetricRequest) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    out["description"] = value["description"]
    out["eventType"] = value["event_type"]
    out["unitName"] = value["unit_name"]
    import capo_appmonetization.types.metric_definition

    out["definition"] = capo_appmonetization.types.metric_definition.serialize_json(
        value["definition"]
    )
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    if "tags" in value:
        import capo_appmonetization.types.tag_map

        out["tags"] = capo_appmonetization.types.tag_map.serialize_json(value["tags"])
    return out


def deserialize_json(data: dict) -> CreateMetricRequest:
    out: CreateMetricRequest = {}  # type: ignore[typeddict-item]
    if data.get("appId") is not None:
        out["app_id"] = data["appId"]
    else:
        out["app_id"] = ""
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
        raise DeserializationError("CreateMetricRequest.definition required")
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
    if data.get("tags") is not None:
        import capo_appmonetization.types.tag_map

        out["tags"] = capo_appmonetization.types.tag_map.deserialize_json(data["tags"])
    return out
