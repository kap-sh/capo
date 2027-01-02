"""Generated from Smithy shape ``com.amazonaws.ec2#AssociateTransitGatewayRouteTableResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.transit_gateway_association


class AssociateTransitGatewayRouteTableResult(TypedDict, closed=True):
    association: NotRequired[
        "capo_ec2.types.transit_gateway_association.TransitGatewayAssociation"
    ]
    """<p>The ID of the association.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> AssociateTransitGatewayRouteTableResult:
    out: AssociateTransitGatewayRouteTableResult = {}  # type: ignore[typeddict-item]
    child_association = el.find("association")
    if child_association is not None:
        import capo_ec2.types.transit_gateway_association

        out["association"] = (
            capo_ec2.types.transit_gateway_association._deserialize_ec2_query(
                child_association
            )
        )
    return out
