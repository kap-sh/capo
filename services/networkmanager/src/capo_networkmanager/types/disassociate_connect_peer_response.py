"""Generated from Smithy shape ``com.amazonaws.networkmanager#DisassociateConnectPeerResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.connect_peer_association


class DisassociateConnectPeerResponse(TypedDict, closed=True):
    connect_peer_association: NotRequired[
        "capo_networkmanager.types.connect_peer_association.ConnectPeerAssociation"
    ]
    """<p>Describes the Connect peer association.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DisassociateConnectPeerResponse:
    out: DisassociateConnectPeerResponse = {}  # type: ignore[typeddict-item]
    if data.get("ConnectPeerAssociation") is not None:
        import capo_networkmanager.types.connect_peer_association

        out["connect_peer_association"] = (
            capo_networkmanager.types.connect_peer_association._deserialize_json(
                data["ConnectPeerAssociation"]
            )
        )
    return out
