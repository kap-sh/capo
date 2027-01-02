"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeCapacityBlockStatusResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.capacity_block_status_set
    import capo_ec2.types.string


class DescribeCapacityBlockStatusResult(TypedDict, closed=True):
    capacity_block_statuses: NotRequired[
        "capo_ec2.types.capacity_block_status_set.CapacityBlockStatusSet"
    ]
    """<p>The availability of capacity for a Capacity Block.</p>"""
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token to use to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DescribeCapacityBlockStatusResult:
    out: DescribeCapacityBlockStatusResult = {}  # type: ignore[typeddict-item]
    child_capacity_block_statuses = el.find("capacityBlockStatusSet")
    if child_capacity_block_statuses is not None:
        import capo_ec2.types.capacity_block_status_set

        out["capacity_block_statuses"] = (
            capo_ec2.types.capacity_block_status_set._deserialize_ec2_query(
                child_capacity_block_statuses
            )
        )
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    return out
