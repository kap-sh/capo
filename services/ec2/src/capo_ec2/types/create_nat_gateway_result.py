"""Generated from Smithy shape ``com.amazonaws.ec2#CreateNatGatewayResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.nat_gateway
    import capo_ec2.types.string


class CreateNatGatewayResult(TypedDict, closed=True):
    client_token: NotRequired["capo_ec2.types.string.String"]
    """<p>Unique, case-sensitive identifier to ensure the idempotency of the request. Only returned if a client token was provided in the request.</p>"""
    nat_gateway: NotRequired["capo_ec2.types.nat_gateway.NatGateway"]
    """<p>Information about the NAT gateway.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> CreateNatGatewayResult:
    out: CreateNatGatewayResult = {}  # type: ignore[typeddict-item]
    child_client_token = el.find("clientToken")
    if child_client_token is not None:
        out["client_token"] = str(child_client_token.text or "")
    child_nat_gateway = el.find("natGateway")
    if child_nat_gateway is not None:
        import capo_ec2.types.nat_gateway

        out["nat_gateway"] = capo_ec2.types.nat_gateway._deserialize_ec2_query(
            child_nat_gateway
        )
    return out
