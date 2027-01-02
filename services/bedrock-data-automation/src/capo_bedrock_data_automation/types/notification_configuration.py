"""Generated from Smithy shape ``com.amazonaws.bedrockdataautomation#NotificationConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_data_automation.types.event_bridge_configuration


class NotificationConfiguration(TypedDict, closed=True):
    event_bridge_configuration: "capo_bedrock_data_automation.types.event_bridge_configuration.EventBridgeConfiguration"
    """Event bridge configuration."""


# --- restJson1 ser/de ---
def _serialize_json(value: NotificationConfiguration) -> dict:
    out: dict = {}
    import capo_bedrock_data_automation.types.event_bridge_configuration

    out["eventBridgeConfiguration"] = (
        capo_bedrock_data_automation.types.event_bridge_configuration._serialize_json(
            value["event_bridge_configuration"]
        )
    )
    return out
