"""Generated from Smithy shape ``com.amazonaws.ec2#CreateTransitGatewayPolicyTableResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.transit_gateway_policy_table


class CreateTransitGatewayPolicyTableResult(TypedDict, closed=True):
    transit_gateway_policy_table: NotRequired[
        "capo_ec2.types.transit_gateway_policy_table.TransitGatewayPolicyTable"
    ]
    """<p>Describes the created transit gateway policy table.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> CreateTransitGatewayPolicyTableResult:
    out: CreateTransitGatewayPolicyTableResult = {}  # type: ignore[typeddict-item]
    child_transit_gateway_policy_table = el.find("transitGatewayPolicyTable")
    if child_transit_gateway_policy_table is not None:
        import capo_ec2.types.transit_gateway_policy_table

        out["transit_gateway_policy_table"] = (
            capo_ec2.types.transit_gateway_policy_table._deserialize_ec2_query(
                child_transit_gateway_policy_table
            )
        )
    return out
