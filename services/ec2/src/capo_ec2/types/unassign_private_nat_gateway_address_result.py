"""Generated from Smithy shape ``com.amazonaws.ec2#UnassignPrivateNatGatewayAddressResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.nat_gateway_address_list
    import capo_ec2.types.nat_gateway_id


class UnassignPrivateNatGatewayAddressResult(TypedDict, closed=True):
    nat_gateway_id: NotRequired["capo_ec2.types.nat_gateway_id.NatGatewayId"]
    """<p>The ID of the NAT gateway.</p>"""
    nat_gateway_addresses: NotRequired[
        "capo_ec2.types.nat_gateway_address_list.NatGatewayAddressList"
    ]
    """<p>Information about the NAT gateway IP addresses.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> UnassignPrivateNatGatewayAddressResult:
    out: UnassignPrivateNatGatewayAddressResult = {}  # type: ignore[typeddict-item]
    child_nat_gateway_id = el.find("natGatewayId")
    if child_nat_gateway_id is not None:
        out["nat_gateway_id"] = str(child_nat_gateway_id.text or "")
    child_nat_gateway_addresses = el.find("natGatewayAddressSet")
    if child_nat_gateway_addresses is not None:
        import capo_ec2.types.nat_gateway_address_list

        out["nat_gateway_addresses"] = (
            capo_ec2.types.nat_gateway_address_list._deserialize_ec2_query(
                child_nat_gateway_addresses
            )
        )
    return out
