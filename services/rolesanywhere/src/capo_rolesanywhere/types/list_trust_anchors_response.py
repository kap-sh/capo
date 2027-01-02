"""Generated from Smithy shape ``com.amazonaws.rolesanywhere#ListTrustAnchorsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rolesanywhere.types.trust_anchor_details


class ListTrustAnchorsResponse(TypedDict, closed=True):
    next_token: NotRequired["str"]
    """<p>A token that indicates where the output should continue from, if a previous request did not show all results. To get the next results, make the request again with this value.</p>"""
    trust_anchors: NotRequired[
        "capo_rolesanywhere.types.trust_anchor_details.TrustAnchorDetails"
    ]
    """<p>A list of trust anchors.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTrustAnchorsResponse:
    out: ListTrustAnchorsResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("trustAnchors") is not None:
        import capo_rolesanywhere.types.trust_anchor_details

        out["trust_anchors"] = (
            capo_rolesanywhere.types.trust_anchor_details._deserialize_json(
                data["trustAnchors"]
            )
        )
    return out
