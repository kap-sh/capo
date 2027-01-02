"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeIpamScopesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.ipam_scope_set
    import capo_ec2.types.next_token


class DescribeIpamScopesResult(TypedDict, closed=True):
    next_token: NotRequired["capo_ec2.types.next_token.NextToken"]
    """<p>The token to use to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p>"""
    ipam_scopes: NotRequired["capo_ec2.types.ipam_scope_set.IpamScopeSet"]
    """<p>The scopes you want information on.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DescribeIpamScopesResult:
    out: DescribeIpamScopesResult = {}  # type: ignore[typeddict-item]
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    child_ipam_scopes = el.find("ipamScopeSet")
    if child_ipam_scopes is not None:
        import capo_ec2.types.ipam_scope_set

        out["ipam_scopes"] = capo_ec2.types.ipam_scope_set._deserialize_ec2_query(
            child_ipam_scopes
        )
    return out
