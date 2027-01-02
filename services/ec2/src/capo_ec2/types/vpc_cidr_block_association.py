"""Generated from Smithy shape ``com.amazonaws.ec2#VpcCidrBlockAssociation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string
    import capo_ec2.types.vpc_cidr_block_state


class VpcCidrBlockAssociation(TypedDict, closed=True):
    association_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The association ID for the IPv4 CIDR block.</p>"""
    cidr_block: NotRequired["capo_ec2.types.string.String"]
    """<p>The IPv4 CIDR block.</p>"""
    cidr_block_state: NotRequired[
        "capo_ec2.types.vpc_cidr_block_state.VpcCidrBlockState"
    ]
    """<p>Information about the state of the CIDR block.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> VpcCidrBlockAssociation:
    out: VpcCidrBlockAssociation = {}  # type: ignore[typeddict-item]
    child_association_id = el.find("associationId")
    if child_association_id is not None:
        out["association_id"] = str(child_association_id.text or "")
    child_cidr_block = el.find("cidrBlock")
    if child_cidr_block is not None:
        out["cidr_block"] = str(child_cidr_block.text or "")
    child_cidr_block_state = el.find("cidrBlockState")
    if child_cidr_block_state is not None:
        import capo_ec2.types.vpc_cidr_block_state

        out["cidr_block_state"] = (
            capo_ec2.types.vpc_cidr_block_state._deserialize_ec2_query(
                child_cidr_block_state
            )
        )
    return out
