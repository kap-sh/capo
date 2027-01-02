"""Generated from Smithy shape ``com.amazonaws.ec2#CreateTransitGatewayPolicyTableEntryResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.transit_gateway_policy_table_entry


class CreateTransitGatewayPolicyTableEntryResult(TypedDict, closed=True):
    transit_gateway_policy_table_entry: NotRequired[
        "capo_ec2.types.transit_gateway_policy_table_entry.TransitGatewayPolicyTableEntry"
    ]
    """<p>Describes a transit gateway policy table entry</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> CreateTransitGatewayPolicyTableEntryResult:
    out: CreateTransitGatewayPolicyTableEntryResult = {}  # type: ignore[typeddict-item]
    child_transit_gateway_policy_table_entry = el.find("transitGatewayPolicyTableEntry")
    if child_transit_gateway_policy_table_entry is not None:
        import capo_ec2.types.transit_gateway_policy_table_entry

        out["transit_gateway_policy_table_entry"] = (
            capo_ec2.types.transit_gateway_policy_table_entry._deserialize_ec2_query(
                child_transit_gateway_policy_table_entry
            )
        )
    return out
