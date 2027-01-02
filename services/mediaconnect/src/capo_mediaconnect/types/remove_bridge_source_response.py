"""Generated from Smithy shape ``com.amazonaws.mediaconnect#RemoveBridgeSourceResponse``."""

from typing_extensions import NotRequired, TypedDict


class RemoveBridgeSourceResponse(TypedDict, closed=True):
    bridge_arn: NotRequired["str"]
    """<p> The ARN of the bridge from which the source was removed. </p>"""
    source_name: NotRequired["str"]
    """<p> The name of the bridge source that was removed. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RemoveBridgeSourceResponse:
    out: RemoveBridgeSourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("bridgeArn") is not None:
        out["bridge_arn"] = data["bridgeArn"]
    if data.get("sourceName") is not None:
        out["source_name"] = data["sourceName"]
    return out
