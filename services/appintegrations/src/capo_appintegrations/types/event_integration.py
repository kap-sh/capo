"""Generated from Smithy shape ``com.amazonaws.appintegrations#EventIntegration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appintegrations.types.arn
    import capo_appintegrations.types.description
    import capo_appintegrations.types.event_bridge_bus
    import capo_appintegrations.types.event_filter
    import capo_appintegrations.types.name
    import capo_appintegrations.types.tag_map


class EventIntegration(TypedDict, closed=True):
    event_integration_arn: NotRequired["capo_appintegrations.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the event integration.</p>"""
    name: NotRequired["capo_appintegrations.types.name.Name"]
    """<p>The name of the event integration.</p>"""
    description: NotRequired["capo_appintegrations.types.description.Description"]
    """<p>The event integration description.</p>"""
    event_filter: NotRequired["capo_appintegrations.types.event_filter.EventFilter"]
    """<p>The event integration filter.</p>"""
    event_bridge_bus: NotRequired[
        "capo_appintegrations.types.event_bridge_bus.EventBridgeBus"
    ]
    """<p>The Amazon EventBridge bus for the event integration.</p>"""
    tags: NotRequired["capo_appintegrations.types.tag_map.TagMap"]
    """<p>The tags used to organize, track, or control access for this resource. For example, { "tags": {"key1":"value1", "key2":"value2"} }.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EventIntegration:
    out: EventIntegration = {}  # type: ignore[typeddict-item]
    if data.get("EventIntegrationArn") is not None:
        out["event_integration_arn"] = data["EventIntegrationArn"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("EventFilter") is not None:
        import capo_appintegrations.types.event_filter

        out["event_filter"] = capo_appintegrations.types.event_filter._deserialize_json(
            data["EventFilter"]
        )
    if data.get("EventBridgeBus") is not None:
        out["event_bridge_bus"] = data["EventBridgeBus"]
    if data.get("Tags") is not None:
        import capo_appintegrations.types.tag_map

        out["tags"] = capo_appintegrations.types.tag_map._deserialize_json(data["Tags"])
    return out
