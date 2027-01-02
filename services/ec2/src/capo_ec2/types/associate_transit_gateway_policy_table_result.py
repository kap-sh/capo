"""Generated from Smithy shape ``com.amazonaws.ec2#AssociateTransitGatewayPolicyTableResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.transit_gateway_policy_table_association


class AssociateTransitGatewayPolicyTableResult(TypedDict, closed=True):
    association: NotRequired[
        "capo_ec2.types.transit_gateway_policy_table_association.TransitGatewayPolicyTableAssociation"
    ]
    """<p>Describes the association of a transit gateway and a transit gateway policy table.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> AssociateTransitGatewayPolicyTableResult:
    out: AssociateTransitGatewayPolicyTableResult = {}  # type: ignore[typeddict-item]
    child_association = el.find("association")
    if child_association is not None:
        import capo_ec2.types.transit_gateway_policy_table_association

        out["association"] = (
            capo_ec2.types.transit_gateway_policy_table_association._deserialize_ec2_query(
                child_association
            )
        )
    return out
