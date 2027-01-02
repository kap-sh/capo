"""Generated from Smithy shape ``com.amazonaws.mediaconnect#DeregisterDestinationEndpointRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.destination_endpoint_arn


class DeregisterDestinationEndpointRequest(TypedDict, closed=True):
    arn: "capo_mediaconnect.types.destination_endpoint_arn.DestinationEndpointArn"
    """<p>The Amazon Resource Name (ARN) of the destination endpoint to deregister.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeregisterDestinationEndpointRequest) -> dict:
    out: dict = {}
    return out
