"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeIpamByoasnResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.byoasn_set
    import capo_ec2.types.string


class DescribeIpamByoasnResult(TypedDict, closed=True):
    byoasns: NotRequired["capo_ec2.types.byoasn_set.ByoasnSet"]
    """<p>ASN and BYOIP CIDR associations.</p>"""
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token to use to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DescribeIpamByoasnResult:
    out: DescribeIpamByoasnResult = {}  # type: ignore[typeddict-item]
    child_byoasns = el.find("byoasnSet")
    if child_byoasns is not None:
        import capo_ec2.types.byoasn_set

        out["byoasns"] = capo_ec2.types.byoasn_set._deserialize_ec2_query(child_byoasns)
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
