"""Generated from Smithy shape ``com.amazonaws.ec2#GpuDeviceInfoList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.gpu_device_info

GpuDeviceInfoList: TypeAlias = list["capo_ec2.types.gpu_device_info.GpuDeviceInfo"]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> GpuDeviceInfoList:
    import capo_ec2.types.gpu_device_info

    out: GpuDeviceInfoList = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.gpu_device_info._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> GpuDeviceInfoList:
    import capo_ec2.types.gpu_device_info

    out: GpuDeviceInfoList = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.gpu_device_info._deserialize_ec2_query(child))
    return out
