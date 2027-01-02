"""Generated from Smithy shape ``com.amazonaws.mediaconnect#UpdateDestinationEndpointResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_mediaconnect.errors import DeserializationError

if TYPE_CHECKING:
    import capo_mediaconnect.types.destination_endpoint


class UpdateDestinationEndpointResponse(TypedDict, closed=True):
    destination_endpoint: (
        "capo_mediaconnect.types.destination_endpoint.DestinationEndpoint"
    )
    """<p>The details of the updated destination endpoint.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateDestinationEndpointResponse:
    out: UpdateDestinationEndpointResponse = {}  # type: ignore[typeddict-item]
    if data.get("destinationEndpoint") is not None:
        import capo_mediaconnect.types.destination_endpoint

        out["destination_endpoint"] = (
            capo_mediaconnect.types.destination_endpoint._deserialize_json(
                data["destinationEndpoint"]
            )
        )
    else:
        raise DeserializationError(
            "UpdateDestinationEndpointResponse.destination_endpoint required"
        )
    return out
