"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeReservedInstancesModificationsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.reserved_instances_modification_list
    import capo_ec2.types.string


class DescribeReservedInstancesModificationsResult(TypedDict, closed=True):
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token to use to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p>"""
    reserved_instances_modifications: NotRequired[
        "capo_ec2.types.reserved_instances_modification_list.ReservedInstancesModificationList"
    ]
    """<p>The Reserved Instance modification information.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DescribeReservedInstancesModificationsResult:
    out: DescribeReservedInstancesModificationsResult = {}  # type: ignore[typeddict-item]
    child_next_token = el.find("nextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    child_reserved_instances_modifications = el.find(
        "reservedInstancesModificationsSet"
    )
    if child_reserved_instances_modifications is not None:
        import capo_ec2.types.reserved_instances_modification_list

        out["reserved_instances_modifications"] = (
            capo_ec2.types.reserved_instances_modification_list._deserialize_ec2_query(
                child_reserved_instances_modifications
            )
        )
    return out
