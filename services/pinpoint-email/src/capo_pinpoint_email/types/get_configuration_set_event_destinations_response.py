"""Generated from Smithy shape ``com.amazonaws.pinpointemail#GetConfigurationSetEventDestinationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint_email.types.event_destinations


class GetConfigurationSetEventDestinationsResponse(TypedDict, closed=True):
    event_destinations: NotRequired[
        "capo_pinpoint_email.types.event_destinations.EventDestinations"
    ]
    """<p>An array that includes all of the events destinations that have been configured for the configuration set.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetConfigurationSetEventDestinationsResponse:
    out: GetConfigurationSetEventDestinationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("EventDestinations") is not None:
        import capo_pinpoint_email.types.event_destinations

        out["event_destinations"] = (
            capo_pinpoint_email.types.event_destinations._deserialize_json(
                data["EventDestinations"]
            )
        )
    return out
