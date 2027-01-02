"""Generated from Smithy shape ``com.amazonaws.mediaconnect#ListedBridge``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.bridge_state


class ListedBridge(TypedDict, closed=True):
    bridge_arn: NotRequired["str"]
    """<p> The ARN of the bridge.</p>"""
    bridge_state: NotRequired["capo_mediaconnect.types.bridge_state.BridgeState"]
    """<p>The state of the bridge. </p>"""
    bridge_type: NotRequired["str"]
    """<p> The type of the bridge.</p>"""
    name: NotRequired["str"]
    """<p> The name of the bridge.</p>"""
    placement_arn: NotRequired["str"]
    """<p> The ARN of the gateway associated with the bridge.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListedBridge:
    out: ListedBridge = {}  # type: ignore[typeddict-item]
    if data.get("bridgeArn") is not None:
        out["bridge_arn"] = data["bridgeArn"]
    if data.get("bridgeState") is not None:
        import capo_mediaconnect.types.bridge_state

        out["bridge_state"] = capo_mediaconnect.types.bridge_state._deserialize_json(
            data["bridgeState"]
        )
    if data.get("bridgeType") is not None:
        out["bridge_type"] = data["bridgeType"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("placementArn") is not None:
        out["placement_arn"] = data["placementArn"]
    return out
