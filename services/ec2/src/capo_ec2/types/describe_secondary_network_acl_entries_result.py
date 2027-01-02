"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeSecondaryNetworkAclEntriesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.secondary_network_acl_entry_list
    import capo_ec2.types.string


class DescribeSecondaryNetworkAclEntriesResult(TypedDict, closed=True):
    secondary_network_acl_entries: NotRequired[
        "capo_ec2.types.secondary_network_acl_entry_list.SecondaryNetworkAclEntryList"
    ]
    """<p>Information about the secondary network ACL entries.</p>"""
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token to use to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DescribeSecondaryNetworkAclEntriesResult:
    out: DescribeSecondaryNetworkAclEntriesResult = {}  # type: ignore[typeddict-item]
    child_secondary_network_acl_entries = el.find("secondaryNetworkAclEntrySet")
    if child_secondary_network_acl_entries is not None:
        import capo_ec2.types.secondary_network_acl_entry_list

        out["secondary_network_acl_entries"] = (
            capo_ec2.types.secondary_network_acl_entry_list._deserialize_ec2_query(
                child_secondary_network_acl_entries
            )
        )
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
