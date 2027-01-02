"""Generated from Smithy shape ``com.amazonaws.ec2#RootDeviceTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.root_device_type

RootDeviceTypeList: TypeAlias = list["capo_ec2.types.root_device_type.RootDeviceType"]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> RootDeviceTypeList:
    import capo_ec2.types.root_device_type

    out: RootDeviceTypeList = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.root_device_type._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> RootDeviceTypeList:
    import capo_ec2.types.root_device_type

    out: RootDeviceTypeList = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.root_device_type._deserialize_ec2_query(child))
    return out
