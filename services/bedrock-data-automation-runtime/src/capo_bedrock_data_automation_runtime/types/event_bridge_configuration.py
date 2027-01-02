"""Generated from Smithy shape ``com.amazonaws.bedrockdataautomationruntime#EventBridgeConfiguration``."""

from typing_extensions import TypedDict


class EventBridgeConfiguration(TypedDict, closed=True):
    event_bridge_enabled: "bool"
    """Event bridge flag."""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: EventBridgeConfiguration) -> dict:
    out: dict = {}
    out["eventBridgeEnabled"] = value["event_bridge_enabled"]
    return out
