"""Generated from Smithy shape ``com.amazonaws.mediaconnect#StandardRouterOutputStreamDetails``."""

from typing_extensions import NotRequired, TypedDict


class StandardRouterOutputStreamDetails(TypedDict, closed=True):
    destination_ip_address: NotRequired["str"]
    """<p>The IP address where the output stream will be sent. This is the destination address that will receive the routed media content.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StandardRouterOutputStreamDetails:
    out: StandardRouterOutputStreamDetails = {}  # type: ignore[typeddict-item]
    if data.get("destinationIpAddress") is not None:
        out["destination_ip_address"] = data["destinationIpAddress"]
    return out
