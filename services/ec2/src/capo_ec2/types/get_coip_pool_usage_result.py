"""Generated from Smithy shape ``com.amazonaws.ec2#GetCoipPoolUsageResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.coip_address_usage_set
    import capo_ec2.types.string


class GetCoipPoolUsageResult(TypedDict, closed=True):
    coip_pool_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the customer-owned address pool.</p>"""
    coip_address_usages: NotRequired[
        "capo_ec2.types.coip_address_usage_set.CoipAddressUsageSet"
    ]
    """<p>Information about the address usage.</p>"""
    local_gateway_route_table_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the local gateway route table.</p>"""
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token to use to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> GetCoipPoolUsageResult:
    out: GetCoipPoolUsageResult = {}  # type: ignore[typeddict-item]
    child_coip_pool_id = el.find("coipPoolId")
    if child_coip_pool_id is not None:
        out["coip_pool_id"] = str(child_coip_pool_id.text or "")
    child_coip_address_usages = el.find("coipAddressUsageSet")
    if child_coip_address_usages is not None:
        import capo_ec2.types.coip_address_usage_set

        out["coip_address_usages"] = (
            capo_ec2.types.coip_address_usage_set._deserialize_ec2_query(
                child_coip_address_usages
            )
        )
    child_local_gateway_route_table_id = el.find("localGatewayRouteTableId")
    if child_local_gateway_route_table_id is not None:
        out["local_gateway_route_table_id"] = str(
            child_local_gateway_route_table_id.text or ""
        )
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
