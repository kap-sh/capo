"""Generated from Smithy shape ``com.amazonaws.mediaconnect#DescribeBridgeResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.bridge


class DescribeBridgeResponse(TypedDict, closed=True):
    bridge: NotRequired["capo_mediaconnect.types.bridge.Bridge"]
    """<p>The bridge that you requested a description of. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeBridgeResponse:
    out: DescribeBridgeResponse = {}  # type: ignore[typeddict-item]
    if data.get("bridge") is not None:
        import capo_mediaconnect.types.bridge

        out["bridge"] = capo_mediaconnect.types.bridge._deserialize_json(data["bridge"])
    return out
