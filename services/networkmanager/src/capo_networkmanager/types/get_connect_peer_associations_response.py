"""Generated from Smithy shape ``com.amazonaws.networkmanager#GetConnectPeerAssociationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.connect_peer_association_list
    import capo_networkmanager.types.next_token


class GetConnectPeerAssociationsResponse(TypedDict, closed=True):
    connect_peer_associations: NotRequired[
        "capo_networkmanager.types.connect_peer_association_list.ConnectPeerAssociationList"
    ]
    """<p>Displays a list of Connect peer associations.</p>"""
    next_token: NotRequired["capo_networkmanager.types.next_token.NextToken"]
    """<p>The token for the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetConnectPeerAssociationsResponse:
    out: GetConnectPeerAssociationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ConnectPeerAssociations") is not None:
        import capo_networkmanager.types.connect_peer_association_list

        out["connect_peer_associations"] = (
            capo_networkmanager.types.connect_peer_association_list._deserialize_json(
                data["ConnectPeerAssociations"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
