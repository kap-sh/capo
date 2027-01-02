"""Generated from Smithy shape ``com.amazonaws.ec2#ModifyTransitGatewayMeteringPolicyResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.transit_gateway_metering_policy


class ModifyTransitGatewayMeteringPolicyResult(TypedDict, closed=True):
    transit_gateway_metering_policy: NotRequired[
        "capo_ec2.types.transit_gateway_metering_policy.TransitGatewayMeteringPolicy"
    ]
    """<p>Information about the modified transit gateway metering policy.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> ModifyTransitGatewayMeteringPolicyResult:
    out: ModifyTransitGatewayMeteringPolicyResult = {}  # type: ignore[typeddict-item]
    child_transit_gateway_metering_policy = el.find("transitGatewayMeteringPolicy")
    if child_transit_gateway_metering_policy is not None:
        import capo_ec2.types.transit_gateway_metering_policy

        out["transit_gateway_metering_policy"] = (
            capo_ec2.types.transit_gateway_metering_policy._deserialize_ec2_query(
                child_transit_gateway_metering_policy
            )
        )
    return out
