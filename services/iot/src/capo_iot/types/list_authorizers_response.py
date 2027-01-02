"""Generated from Smithy shape ``com.amazonaws.iot#ListAuthorizersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.authorizers
    import capo_iot.types.marker


class ListAuthorizersResponse(TypedDict, closed=True):
    authorizers: NotRequired["capo_iot.types.authorizers.Authorizers"]
    """<p>The authorizers.</p>"""
    next_marker: NotRequired["capo_iot.types.marker.Marker"]
    """<p>A marker used to get the next set of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListAuthorizersResponse:
    out: ListAuthorizersResponse = {}  # type: ignore[typeddict-item]
    if data.get("authorizers") is not None:
        import capo_iot.types.authorizers

        out["authorizers"] = capo_iot.types.authorizers._deserialize_json(
            data["authorizers"]
        )
    if data.get("nextMarker") is not None:
        out["next_marker"] = data["nextMarker"]
    return out
