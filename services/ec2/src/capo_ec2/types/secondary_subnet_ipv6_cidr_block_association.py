"""Generated from Smithy shape ``com.amazonaws.ec2#SecondarySubnetIpv6CidrBlockAssociation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.secondary_subnet_cidr_association_id
    import capo_ec2.types.secondary_subnet_cidr_block_association_state
    import capo_ec2.types.string


class SecondarySubnetIpv6CidrBlockAssociation(TypedDict, closed=True):
    association_id: NotRequired[
        "capo_ec2.types.secondary_subnet_cidr_association_id.SecondarySubnetCidrAssociationId"
    ]
    """<p>The association ID for the IPv6 CIDR block.</p>"""
    ipv6_cidr_block: NotRequired["capo_ec2.types.string.String"]
    """<p>The IPv6 CIDR block.</p>"""
    state: NotRequired[
        "capo_ec2.types.secondary_subnet_cidr_block_association_state.SecondarySubnetCidrBlockAssociationState"
    ]
    """<p>The state of the CIDR block association.</p>"""
    state_reason: NotRequired["capo_ec2.types.string.String"]
    """<p>The reason for the current state of the CIDR block association.</p>"""


# --- ec2Query ser/de ---
def serialize_ec2_query(
    value: SecondarySubnetIpv6CidrBlockAssociation,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "association_id" in value:
        pairs.append((f"{key_prefix}AssociationId", str(value["association_id"])))
    if "ipv6_cidr_block" in value:
        pairs.append((f"{key_prefix}Ipv6CidrBlock", str(value["ipv6_cidr_block"])))
    if "state" in value:
        import capo_ec2.types.secondary_subnet_cidr_block_association_state

        capo_ec2.types.secondary_subnet_cidr_block_association_state.serialize_ec2_query(
            value["state"], pairs, f"{key_prefix}State"
        )
    if "state_reason" in value:
        pairs.append((f"{key_prefix}StateReason", str(value["state_reason"])))


def deserialize_ec2_query(el: Element) -> SecondarySubnetIpv6CidrBlockAssociation:
    out: SecondarySubnetIpv6CidrBlockAssociation = {}  # type: ignore[typeddict-item]
    child_association_id = el.find("associationId")
    if child_association_id is not None:
        out["association_id"] = str(child_association_id.text or "")
    child_ipv6_cidr_block = el.find("ipv6CidrBlock")
    if child_ipv6_cidr_block is not None:
        out["ipv6_cidr_block"] = str(child_ipv6_cidr_block.text or "")
    child_state = el.find("state")
    if child_state is not None:
        import capo_ec2.types.secondary_subnet_cidr_block_association_state

        out["state"] = (
            capo_ec2.types.secondary_subnet_cidr_block_association_state.deserialize_ec2_query(
                child_state
            )
        )
    child_state_reason = el.find("stateReason")
    if child_state_reason is not None:
        out["state_reason"] = str(child_state_reason.text or "")
    return out
