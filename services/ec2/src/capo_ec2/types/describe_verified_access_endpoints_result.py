"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeVerifiedAccessEndpointsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.next_token
    import capo_ec2.types.verified_access_endpoint_list


class DescribeVerifiedAccessEndpointsResult(TypedDict, closed=True):
    verified_access_endpoints: NotRequired[
        "capo_ec2.types.verified_access_endpoint_list.VerifiedAccessEndpointList"
    ]
    """<p>Details about the Verified Access endpoints.</p>"""
    next_token: NotRequired["capo_ec2.types.next_token.NextToken"]
    """<p>The token to use to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DescribeVerifiedAccessEndpointsResult:
    out: DescribeVerifiedAccessEndpointsResult = {}  # type: ignore[typeddict-item]
    child_verified_access_endpoints = el.find("verifiedAccessEndpointSet")
    if child_verified_access_endpoints is not None:
        import capo_ec2.types.verified_access_endpoint_list

        out["verified_access_endpoints"] = (
            capo_ec2.types.verified_access_endpoint_list._deserialize_ec2_query(
                child_verified_access_endpoints
            )
        )
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
