"""Generated from Smithy shape ``com.amazonaws.networkmanager#BgpOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.long


class BgpOptions(TypedDict, closed=True):
    peer_asn: NotRequired["capo_networkmanager.types.long.Long"]
    """<p>The Peer ASN of the BGP.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BgpOptions) -> dict:
    out: dict = {}
    if "peer_asn" in value:
        out["PeerAsn"] = value["peer_asn"]
    return out
