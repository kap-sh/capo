"""Generated from Smithy shape ``com.amazonaws.mediaconnect#RegisterDestinationEndpointResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_mediaconnect.errors import DeserializationError

if TYPE_CHECKING:
    import capo_mediaconnect.types.destination_endpoint


class RegisterDestinationEndpointResponse(TypedDict, closed=True):
    destination_endpoint: (
        "capo_mediaconnect.types.destination_endpoint.DestinationEndpoint"
    )
    """<p>The details of the destination endpoint that was registered.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RegisterDestinationEndpointResponse:
    out: RegisterDestinationEndpointResponse = {}  # type: ignore[typeddict-item]
    if data.get("destinationEndpoint") is not None:
        import capo_mediaconnect.types.destination_endpoint

        out["destination_endpoint"] = (
            capo_mediaconnect.types.destination_endpoint._deserialize_json(
                data["destinationEndpoint"]
            )
        )
    else:
        raise DeserializationError(
            "RegisterDestinationEndpointResponse.destination_endpoint required"
        )
    return out
