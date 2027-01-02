"""Generated from Smithy shape ``com.amazonaws.mediaconnect#EgressGatewayBridge``."""

from typing_extensions import NotRequired, TypedDict


class EgressGatewayBridge(TypedDict, closed=True):
    instance_id: NotRequired["str"]
    """<p> The ID of the instance running this bridge.</p>"""
    max_bitrate: NotRequired["int"]
    """<p> The maximum expected bitrate (in bps) of the egress bridge.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EgressGatewayBridge:
    out: EgressGatewayBridge = {}  # type: ignore[typeddict-item]
    if data.get("instanceId") is not None:
        out["instance_id"] = data["instanceId"]
    if data.get("maxBitrate") is not None:
        out["max_bitrate"] = data["maxBitrate"]
    return out
