"""Generated from Smithy shape ``com.amazonaws.mediaconnect#UpdateBridgeSourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.bridge_source


class UpdateBridgeSourceResponse(TypedDict, closed=True):
    bridge_arn: NotRequired["str"]
    """<p> The ARN of the updated bridge source. </p>"""
    source: NotRequired["capo_mediaconnect.types.bridge_source.BridgeSource"]
    """<p> The updated bridge source. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateBridgeSourceResponse:
    out: UpdateBridgeSourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("bridgeArn") is not None:
        out["bridge_arn"] = data["bridgeArn"]
    if data.get("source") is not None:
        import capo_mediaconnect.types.bridge_source

        out["source"] = capo_mediaconnect.types.bridge_source._deserialize_json(
            data["source"]
        )
    return out
