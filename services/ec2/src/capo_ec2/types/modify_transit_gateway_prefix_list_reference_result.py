"""Generated from Smithy shape ``com.amazonaws.ec2#ModifyTransitGatewayPrefixListReferenceResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.transit_gateway_prefix_list_reference


class ModifyTransitGatewayPrefixListReferenceResult(TypedDict, closed=True):
    transit_gateway_prefix_list_reference: NotRequired[
        "capo_ec2.types.transit_gateway_prefix_list_reference.TransitGatewayPrefixListReference"
    ]
    """<p>Information about the prefix list reference.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(
    el: Element,
) -> ModifyTransitGatewayPrefixListReferenceResult:
    out: ModifyTransitGatewayPrefixListReferenceResult = {}  # type: ignore[typeddict-item]
    child_transit_gateway_prefix_list_reference = el.find(
        "transitGatewayPrefixListReference"
    )
    if child_transit_gateway_prefix_list_reference is not None:
        import capo_ec2.types.transit_gateway_prefix_list_reference

        out["transit_gateway_prefix_list_reference"] = (
            capo_ec2.types.transit_gateway_prefix_list_reference._deserialize_ec2_query(
                child_transit_gateway_prefix_list_reference
            )
        )
    return out
