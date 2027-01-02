"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeHostsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.host_list
    import capo_ec2.types.string


class DescribeHostsResult(TypedDict, closed=True):
    hosts: NotRequired["capo_ec2.types.host_list.HostList"]
    """<p>Information about the Dedicated Hosts.</p>"""
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token to use to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DescribeHostsResult:
    out: DescribeHostsResult = {}  # type: ignore[typeddict-item]
    child_hosts = el.find("hostSet")
    if child_hosts is not None:
        import capo_ec2.types.host_list

        out["hosts"] = capo_ec2.types.host_list._deserialize_ec2_query(child_hosts)
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
