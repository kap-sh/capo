"""Generated from Smithy shape ``com.amazonaws.mediaconnect#UpdateBridgeStateResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.desired_state


class UpdateBridgeStateResponse(TypedDict, closed=True):
    bridge_arn: NotRequired["str"]
    """<p>The ARN of the updated bridge. </p>"""
    desired_state: NotRequired["capo_mediaconnect.types.desired_state.DesiredState"]
    """<p> The new state of the bridge. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateBridgeStateResponse:
    out: UpdateBridgeStateResponse = {}  # type: ignore[typeddict-item]
    if data.get("bridgeArn") is not None:
        out["bridge_arn"] = data["bridgeArn"]
    if data.get("desiredState") is not None:
        import capo_mediaconnect.types.desired_state

        out["desired_state"] = capo_mediaconnect.types.desired_state._deserialize_json(
            data["desiredState"]
        )
    return out
