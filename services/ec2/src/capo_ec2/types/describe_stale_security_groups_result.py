"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeStaleSecurityGroupsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.stale_security_group_set
    import capo_ec2.types.string


class DescribeStaleSecurityGroupsResult(TypedDict, closed=True):
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token to include in another request to get the next page of items. This value is <code>null</code> when there are no more items to return.</p>"""
    stale_security_group_set: NotRequired[
        "capo_ec2.types.stale_security_group_set.StaleSecurityGroupSet"
    ]
    """<p>Information about the stale security groups.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DescribeStaleSecurityGroupsResult:
    out: DescribeStaleSecurityGroupsResult = {}  # type: ignore[typeddict-item]
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    child_stale_security_group_set = el.find("staleSecurityGroupSet")
    if child_stale_security_group_set is not None:
        import capo_ec2.types.stale_security_group_set

        out["stale_security_group_set"] = (
            capo_ec2.types.stale_security_group_set._deserialize_ec2_query(
                child_stale_security_group_set
            )
        )
    return out
