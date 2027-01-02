"""Generated from Smithy shape ``com.amazonaws.ec2#GetTransitGatewayPolicyTableAssociationsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string
    import capo_ec2.types.transit_gateway_policy_table_association_list


class GetTransitGatewayPolicyTableAssociationsResult(TypedDict, closed=True):
    associations: NotRequired[
        "capo_ec2.types.transit_gateway_policy_table_association_list.TransitGatewayPolicyTableAssociationList"
    ]
    """<p>Returns details about the transit gateway policy table association.</p>"""
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token for the next page of results.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(
    el: Element,
) -> GetTransitGatewayPolicyTableAssociationsResult:
    out: GetTransitGatewayPolicyTableAssociationsResult = {}  # type: ignore[typeddict-item]
    child_associations = el.find("associations")
    if child_associations is not None:
        import capo_ec2.types.transit_gateway_policy_table_association_list

        out["associations"] = (
            capo_ec2.types.transit_gateway_policy_table_association_list._deserialize_ec2_query(
                child_associations
            )
        )
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
