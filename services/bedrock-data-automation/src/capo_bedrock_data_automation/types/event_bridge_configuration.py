"""Generated from Smithy shape ``com.amazonaws.bedrockdataautomation#EventBridgeConfiguration``."""

from typing_extensions import TypedDict


class EventBridgeConfiguration(TypedDict, closed=True):
    event_bridge_enabled: "bool"
    """Event bridge flag."""


# --- restJson1 ser/de ---
def _serialize_json(value: EventBridgeConfiguration) -> dict:
    out: dict = {}
    out["eventBridgeEnabled"] = value["event_bridge_enabled"]
    return out
