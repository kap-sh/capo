"""Generated from Smithy shape ``com.amazonaws.ec2#TransitGatewayMeteringPolicyEntryList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.transit_gateway_metering_policy_entry

TransitGatewayMeteringPolicyEntryList: TypeAlias = list[
    "capo_ec2.types.transit_gateway_metering_policy_entry.TransitGatewayMeteringPolicyEntry"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> TransitGatewayMeteringPolicyEntryList:
    import capo_ec2.types.transit_gateway_metering_policy_entry

    out: TransitGatewayMeteringPolicyEntryList = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.transit_gateway_metering_policy_entry._deserialize_ec2_query(
                child
            )
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> TransitGatewayMeteringPolicyEntryList:
    import capo_ec2.types.transit_gateway_metering_policy_entry

    out: TransitGatewayMeteringPolicyEntryList = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.transit_gateway_metering_policy_entry._deserialize_ec2_query(
                child
            )
        )
    return out
