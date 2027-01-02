"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeSecondarySubnetsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.secondary_subnet_list
    import capo_ec2.types.string


class DescribeSecondarySubnetsResult(TypedDict, closed=True):
    secondary_subnets: NotRequired[
        "capo_ec2.types.secondary_subnet_list.SecondarySubnetList"
    ]
    """<p>Information about the secondary subnets.</p>"""
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token to use to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DescribeSecondarySubnetsResult:
    out: DescribeSecondarySubnetsResult = {}  # type: ignore[typeddict-item]
    child_secondary_subnets = el.find("secondarySubnetSet")
    if child_secondary_subnets is not None:
        import capo_ec2.types.secondary_subnet_list

        out["secondary_subnets"] = (
            capo_ec2.types.secondary_subnet_list._deserialize_ec2_query(
                child_secondary_subnets
            )
        )
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
