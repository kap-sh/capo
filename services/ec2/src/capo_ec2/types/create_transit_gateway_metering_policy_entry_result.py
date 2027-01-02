"""Generated from Smithy shape ``com.amazonaws.ec2#CreateTransitGatewayMeteringPolicyEntryResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.transit_gateway_metering_policy_entry


class CreateTransitGatewayMeteringPolicyEntryResult(TypedDict, closed=True):
    transit_gateway_metering_policy_entry: NotRequired[
        "capo_ec2.types.transit_gateway_metering_policy_entry.TransitGatewayMeteringPolicyEntry"
    ]
    """<p>Information about the created transit gateway metering policy entry.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(
    el: Element,
) -> CreateTransitGatewayMeteringPolicyEntryResult:
    out: CreateTransitGatewayMeteringPolicyEntryResult = {}  # type: ignore[typeddict-item]
    child_transit_gateway_metering_policy_entry = el.find(
        "transitGatewayMeteringPolicyEntry"
    )
    if child_transit_gateway_metering_policy_entry is not None:
        import capo_ec2.types.transit_gateway_metering_policy_entry

        out["transit_gateway_metering_policy_entry"] = (
            capo_ec2.types.transit_gateway_metering_policy_entry._deserialize_ec2_query(
                child_transit_gateway_metering_policy_entry
            )
        )
    return out
