"""Generated from Smithy shape ``com.amazonaws.mediaconnect#UpdateBridgeOutputResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.bridge_output


class UpdateBridgeOutputResponse(TypedDict, closed=True):
    bridge_arn: NotRequired["str"]
    """<p> The ARN of the bridge that was updated. </p>"""
    output: NotRequired["capo_mediaconnect.types.bridge_output.BridgeOutput"]
    """<p> The bridge output that was updated. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateBridgeOutputResponse:
    out: UpdateBridgeOutputResponse = {}  # type: ignore[typeddict-item]
    if data.get("bridgeArn") is not None:
        out["bridge_arn"] = data["bridgeArn"]
    if data.get("output") is not None:
        import capo_mediaconnect.types.bridge_output

        out["output"] = capo_mediaconnect.types.bridge_output._deserialize_json(
            data["output"]
        )
    return out
