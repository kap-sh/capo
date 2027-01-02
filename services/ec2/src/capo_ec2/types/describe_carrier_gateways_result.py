"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeCarrierGatewaysResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.carrier_gateway_set
    import capo_ec2.types.string


class DescribeCarrierGatewaysResult(TypedDict, closed=True):
    carrier_gateways: NotRequired[
        "capo_ec2.types.carrier_gateway_set.CarrierGatewaySet"
    ]
    """<p>Information about the carrier gateway.</p>"""
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token to use to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DescribeCarrierGatewaysResult:
    out: DescribeCarrierGatewaysResult = {}  # type: ignore[typeddict-item]
    child_carrier_gateways = el.find("carrierGatewaySet")
    if child_carrier_gateways is not None:
        import capo_ec2.types.carrier_gateway_set

        out["carrier_gateways"] = (
            capo_ec2.types.carrier_gateway_set._deserialize_ec2_query(
                child_carrier_gateways
            )
        )
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
