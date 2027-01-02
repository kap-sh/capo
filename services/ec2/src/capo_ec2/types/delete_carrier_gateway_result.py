"""Generated from Smithy shape ``com.amazonaws.ec2#DeleteCarrierGatewayResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.carrier_gateway


class DeleteCarrierGatewayResult(TypedDict, closed=True):
    carrier_gateway: NotRequired["capo_ec2.types.carrier_gateway.CarrierGateway"]
    """<p>Information about the carrier gateway.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DeleteCarrierGatewayResult:
    out: DeleteCarrierGatewayResult = {}  # type: ignore[typeddict-item]
    child_carrier_gateway = el.find("carrierGateway")
    if child_carrier_gateway is not None:
        import capo_ec2.types.carrier_gateway

        out["carrier_gateway"] = capo_ec2.types.carrier_gateway._deserialize_ec2_query(
            child_carrier_gateway
        )
    return out
