"""Generated from Smithy shape ``com.amazonaws.appintegrations#CreateEventIntegrationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appintegrations.types.description
    import capo_appintegrations.types.event_bridge_bus
    import capo_appintegrations.types.event_filter
    import capo_appintegrations.types.idempotency_token
    import capo_appintegrations.types.name
    import capo_appintegrations.types.tag_map


class CreateEventIntegrationRequest(TypedDict, closed=True):
    name: "capo_appintegrations.types.name.Name"
    """<p>The name of the event integration.</p>"""
    description: NotRequired["capo_appintegrations.types.description.Description"]
    """<p>The description of the event integration.</p>"""
    event_filter: "capo_appintegrations.types.event_filter.EventFilter"
    """<p>The event filter.</p>"""
    event_bridge_bus: "capo_appintegrations.types.event_bridge_bus.EventBridgeBus"
    """<p>The EventBridge bus.</p>"""
    client_token: NotRequired[
        "capo_appintegrations.types.idempotency_token.IdempotencyToken"
    ]
    """<p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided, the Amazon Web Services SDK populates this field. For more information about idempotency, see <a href="https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/">Making retries safe with idempotent APIs</a>.</p>"""
    tags: NotRequired["capo_appintegrations.types.tag_map.TagMap"]
    """<p>The tags used to organize, track, or control access for this resource. For example, { "tags": {"key1":"value1", "key2":"value2"} }.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateEventIntegrationRequest) -> dict:
    out: dict = {}
    out["Name"] = value["name"]
    if "description" in value:
        out["Description"] = value["description"]
    import capo_appintegrations.types.event_filter

    out["EventFilter"] = capo_appintegrations.types.event_filter._serialize_json(
        value["event_filter"]
    )
    out["EventBridgeBus"] = value["event_bridge_bus"]
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    if "tags" in value:
        import capo_appintegrations.types.tag_map

        out["Tags"] = capo_appintegrations.types.tag_map._serialize_json(value["tags"])
    return out
