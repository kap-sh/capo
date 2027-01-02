"""Generated from Smithy shape ``com.amazonaws.mediaconnect#UpdateIngressGatewayBridgeRequest``."""

from typing_extensions import NotRequired, TypedDict


class UpdateIngressGatewayBridgeRequest(TypedDict, closed=True):
    max_bitrate: NotRequired["int"]
    """<p> The maximum expected bitrate (in bps).</p>"""
    max_outputs: NotRequired["int"]
    """<p> The maximum number of expected outputs.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateIngressGatewayBridgeRequest) -> dict:
    out: dict = {}
    if "max_bitrate" in value:
        out["maxBitrate"] = value["max_bitrate"]
    if "max_outputs" in value:
        out["maxOutputs"] = value["max_outputs"]
    return out
