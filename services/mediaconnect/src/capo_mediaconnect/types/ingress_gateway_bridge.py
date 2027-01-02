"""Generated from Smithy shape ``com.amazonaws.mediaconnect#IngressGatewayBridge``."""

from typing_extensions import NotRequired, TypedDict


class IngressGatewayBridge(TypedDict, closed=True):
    instance_id: NotRequired["str"]
    """<p>The ID of the instance running this bridge. </p>"""
    max_bitrate: NotRequired["int"]
    """<p>The maximum expected bitrate (in bps) of the ingress bridge. </p>"""
    max_outputs: NotRequired["int"]
    """<p>The maximum number of outputs on the ingress bridge. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> IngressGatewayBridge:
    out: IngressGatewayBridge = {}  # type: ignore[typeddict-item]
    if data.get("instanceId") is not None:
        out["instance_id"] = data["instanceId"]
    if data.get("maxBitrate") is not None:
        out["max_bitrate"] = data["maxBitrate"]
    if data.get("maxOutputs") is not None:
        out["max_outputs"] = data["maxOutputs"]
    return out
