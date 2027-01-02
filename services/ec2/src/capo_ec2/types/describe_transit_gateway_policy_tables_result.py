"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeTransitGatewayPolicyTablesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string
    import capo_ec2.types.transit_gateway_policy_table_list


class DescribeTransitGatewayPolicyTablesResult(TypedDict, closed=True):
    transit_gateway_policy_tables: NotRequired[
        "capo_ec2.types.transit_gateway_policy_table_list.TransitGatewayPolicyTableList"
    ]
    """<p>Describes the transit gateway policy tables.</p>"""
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token for the next page of results.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DescribeTransitGatewayPolicyTablesResult:
    out: DescribeTransitGatewayPolicyTablesResult = {}  # type: ignore[typeddict-item]
    child_transit_gateway_policy_tables = el.find("transitGatewayPolicyTables")
    if child_transit_gateway_policy_tables is not None:
        import capo_ec2.types.transit_gateway_policy_table_list

        out["transit_gateway_policy_tables"] = (
            capo_ec2.types.transit_gateway_policy_table_list._deserialize_ec2_query(
                child_transit_gateway_policy_tables
            )
        )
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
