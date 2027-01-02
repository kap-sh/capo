"""Generated from Smithy shape ``com.amazonaws.ec2#DisassociateSecurityGroupVpcResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.security_group_vpc_association_state


class DisassociateSecurityGroupVpcResult(TypedDict, closed=True):
    state: NotRequired[
        "capo_ec2.types.security_group_vpc_association_state.SecurityGroupVpcAssociationState"
    ]
    """<p>The state of the disassociation.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DisassociateSecurityGroupVpcResult:
    out: DisassociateSecurityGroupVpcResult = {}  # type: ignore[typeddict-item]
    child_state = el.find("state")
    if child_state is not None:
        import capo_ec2.types.security_group_vpc_association_state

        out["state"] = (
            capo_ec2.types.security_group_vpc_association_state._deserialize_ec2_query(
                child_state
            )
        )
    return out
