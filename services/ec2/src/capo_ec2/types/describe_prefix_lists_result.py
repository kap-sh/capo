"""Generated from Smithy shape ``com.amazonaws.ec2#DescribePrefixListsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.prefix_list_set
    import capo_ec2.types.string


class DescribePrefixListsResult(TypedDict, closed=True):
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token to use to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p>"""
    prefix_lists: NotRequired["capo_ec2.types.prefix_list_set.PrefixListSet"]
    """<p>All available prefix lists.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DescribePrefixListsResult:
    out: DescribePrefixListsResult = {}  # type: ignore[typeddict-item]
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    child_prefix_lists = el.find("prefixListSet")
    if child_prefix_lists is not None:
        import capo_ec2.types.prefix_list_set

        out["prefix_lists"] = capo_ec2.types.prefix_list_set._deserialize_ec2_query(
            child_prefix_lists
        )
    return out
