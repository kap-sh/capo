"""Generated from Smithy shape ``com.amazonaws.networkmanager#ListPeeringsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.next_token
    import capo_networkmanager.types.peering_list


class ListPeeringsResponse(TypedDict, closed=True):
    peerings: NotRequired["capo_networkmanager.types.peering_list.PeeringList"]
    """<p>Lists the transit gateway peerings for the <code>ListPeerings</code> request.</p>"""
    next_token: NotRequired["capo_networkmanager.types.next_token.NextToken"]
    """<p>The token for the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListPeeringsResponse:
    out: ListPeeringsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Peerings") is not None:
        import capo_networkmanager.types.peering_list

        out["peerings"] = capo_networkmanager.types.peering_list._deserialize_json(
            data["Peerings"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
