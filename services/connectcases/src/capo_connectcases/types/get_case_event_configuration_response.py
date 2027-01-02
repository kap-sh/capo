"""Generated from Smithy shape ``com.amazonaws.connectcases#GetCaseEventConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_connectcases.errors import DeserializationError

if TYPE_CHECKING:
    import capo_connectcases.types.event_bridge_configuration


class GetCaseEventConfigurationResponse(TypedDict, closed=True):
    event_bridge: (
        "capo_connectcases.types.event_bridge_configuration.EventBridgeConfiguration"
    )
    """<p>Configuration to enable EventBridge case event delivery and determine what data is delivered.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetCaseEventConfigurationResponse:
    out: GetCaseEventConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("eventBridge") is not None:
        import capo_connectcases.types.event_bridge_configuration

        out["event_bridge"] = (
            capo_connectcases.types.event_bridge_configuration._deserialize_json(
                data["eventBridge"]
            )
        )
    else:
        raise DeserializationError(
            "GetCaseEventConfigurationResponse.event_bridge required"
        )
    return out
