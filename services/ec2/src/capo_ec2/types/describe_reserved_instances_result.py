"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeReservedInstancesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.reserved_instances_list


class DescribeReservedInstancesResult(TypedDict, closed=True):
    reserved_instances: NotRequired[
        "capo_ec2.types.reserved_instances_list.ReservedInstancesList"
    ]
    """<p>A list of Reserved Instances.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DescribeReservedInstancesResult:
    out: DescribeReservedInstancesResult = {}  # type: ignore[typeddict-item]
    child_reserved_instances = el.find("reservedInstancesSet")
    if child_reserved_instances is not None:
        import capo_ec2.types.reserved_instances_list

        out["reserved_instances"] = (
            capo_ec2.types.reserved_instances_list._deserialize_ec2_query(
                child_reserved_instances
            )
        )
    return out
