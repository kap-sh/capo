"""Generated from Smithy shape ``com.amazonaws.ec2#TransitGatewayConnectRequestBgpOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.long


class TransitGatewayConnectRequestBgpOptions(TypedDict, closed=True):
    peer_asn: NotRequired["capo_ec2.types.long.Long"]
    """<p>The peer Autonomous System Number (ASN).</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: TransitGatewayConnectRequestBgpOptions,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "peer_asn" in value:
        pairs.append((f"{key_prefix}PeerAsn", str(value["peer_asn"])))
