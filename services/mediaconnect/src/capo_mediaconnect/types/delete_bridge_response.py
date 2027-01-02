"""Generated from Smithy shape ``com.amazonaws.mediaconnect#DeleteBridgeResponse``."""

from typing_extensions import NotRequired, TypedDict


class DeleteBridgeResponse(TypedDict, closed=True):
    bridge_arn: NotRequired["str"]
    """<p> The ARN of the deleted bridge.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteBridgeResponse:
    out: DeleteBridgeResponse = {}  # type: ignore[typeddict-item]
    if data.get("bridgeArn") is not None:
        out["bridge_arn"] = data["bridgeArn"]
    return out
