"""Generated from Smithy shape ``com.amazonaws.iot#ListPolicyPrincipalsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.marker
    import capo_iot.types.principals


class ListPolicyPrincipalsResponse(TypedDict, closed=True):
    principals: NotRequired["capo_iot.types.principals.Principals"]
    """<p>The descriptions of the principals.</p>"""
    next_marker: NotRequired["capo_iot.types.marker.Marker"]
    """<p>The marker for the next set of results, or null if there are no additional results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListPolicyPrincipalsResponse:
    out: ListPolicyPrincipalsResponse = {}  # type: ignore[typeddict-item]
    if data.get("principals") is not None:
        import capo_iot.types.principals

        out["principals"] = capo_iot.types.principals._deserialize_json(
            data["principals"]
        )
    if data.get("nextMarker") is not None:
        out["next_marker"] = data["nextMarker"]
    return out
