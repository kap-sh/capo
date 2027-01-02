"""Generated from Smithy shape ``com.amazonaws.ec2#GetTransitGatewayPrefixListReferencesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string
    import capo_ec2.types.transit_gateway_prefix_list_reference_set


class GetTransitGatewayPrefixListReferencesResult(TypedDict, closed=True):
    transit_gateway_prefix_list_references: NotRequired[
        "capo_ec2.types.transit_gateway_prefix_list_reference_set.TransitGatewayPrefixListReferenceSet"
    ]
    """<p>Information about the prefix list references.</p>"""
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token to use to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> GetTransitGatewayPrefixListReferencesResult:
    out: GetTransitGatewayPrefixListReferencesResult = {}  # type: ignore[typeddict-item]
    child_transit_gateway_prefix_list_references = el.find(
        "transitGatewayPrefixListReferenceSet"
    )
    if child_transit_gateway_prefix_list_references is not None:
        import capo_ec2.types.transit_gateway_prefix_list_reference_set

        out["transit_gateway_prefix_list_references"] = (
            capo_ec2.types.transit_gateway_prefix_list_reference_set._deserialize_ec2_query(
                child_transit_gateway_prefix_list_references
            )
        )
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
