"""Generated from Smithy shape ``com.amazonaws.ec2#UnsupportedInstanceTypeSet``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.instance_type_item

UnsupportedInstanceTypeSet: TypeAlias = list[
    "capo_ec2.types.instance_type_item.InstanceTypeItem"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> UnsupportedInstanceTypeSet:
    import capo_ec2.types.instance_type_item

    out: UnsupportedInstanceTypeSet = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.instance_type_item._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> UnsupportedInstanceTypeSet:
    import capo_ec2.types.instance_type_item

    out: UnsupportedInstanceTypeSet = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.instance_type_item._deserialize_ec2_query(child))
    return out
