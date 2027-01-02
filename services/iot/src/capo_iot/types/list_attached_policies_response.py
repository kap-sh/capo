"""Generated from Smithy shape ``com.amazonaws.iot#ListAttachedPoliciesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.marker
    import capo_iot.types.policies


class ListAttachedPoliciesResponse(TypedDict, closed=True):
    policies: NotRequired["capo_iot.types.policies.Policies"]
    """<p>The policies.</p>"""
    next_marker: NotRequired["capo_iot.types.marker.Marker"]
    """<p>The token to retrieve the next set of results, or ``null`` if there are no more results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListAttachedPoliciesResponse:
    out: ListAttachedPoliciesResponse = {}  # type: ignore[typeddict-item]
    if data.get("policies") is not None:
        import capo_iot.types.policies

        out["policies"] = capo_iot.types.policies._deserialize_json(data["policies"])
    if data.get("nextMarker") is not None:
        out["next_marker"] = data["nextMarker"]
    return out
