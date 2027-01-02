"""Generated from Smithy shape ``com.amazonaws.mediaconnect#RemoveBridgeOutputResponse``."""

from typing_extensions import NotRequired, TypedDict


class RemoveBridgeOutputResponse(TypedDict, closed=True):
    bridge_arn: NotRequired["str"]
    """<p> The ARN of the bridge from which the output was removed. </p>"""
    output_name: NotRequired["str"]
    """<p> The name of the bridge output that was removed. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RemoveBridgeOutputResponse:
    out: RemoveBridgeOutputResponse = {}  # type: ignore[typeddict-item]
    if data.get("bridgeArn") is not None:
        out["bridge_arn"] = data["bridgeArn"]
    if data.get("outputName") is not None:
        out["output_name"] = data["outputName"]
    return out
