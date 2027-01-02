"""Generated from Smithy shape ``com.amazonaws.networkmanager#AssociateConnectPeerResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.connect_peer_association


class AssociateConnectPeerResponse(TypedDict, closed=True):
    connect_peer_association: NotRequired[
        "capo_networkmanager.types.connect_peer_association.ConnectPeerAssociation"
    ]
    """<p>The response to the Connect peer request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AssociateConnectPeerResponse:
    out: AssociateConnectPeerResponse = {}  # type: ignore[typeddict-item]
    if data.get("ConnectPeerAssociation") is not None:
        import capo_networkmanager.types.connect_peer_association

        out["connect_peer_association"] = (
            capo_networkmanager.types.connect_peer_association._deserialize_json(
                data["ConnectPeerAssociation"]
            )
        )
    return out
