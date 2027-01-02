"""Generated from Smithy shape ``com.amazonaws.supplychain#GetDataIntegrationEventResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_supplychain.errors import DeserializationError

if TYPE_CHECKING:
    import capo_supplychain.types.data_integration_event


class GetDataIntegrationEventResponse(TypedDict, closed=True):
    event: "capo_supplychain.types.data_integration_event.DataIntegrationEvent"
    """<p>The details of the DataIntegrationEvent returned.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetDataIntegrationEventResponse:
    out: GetDataIntegrationEventResponse = {}  # type: ignore[typeddict-item]
    if data.get("event") is not None:
        import capo_supplychain.types.data_integration_event

        out["event"] = capo_supplychain.types.data_integration_event._deserialize_json(
            data["event"]
        )
    else:
        raise DeserializationError("GetDataIntegrationEventResponse.event required")
    return out
