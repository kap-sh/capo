"""Generated from Smithy shape ``com.amazonaws.ec2#FpgaDeviceInfoList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.fpga_device_info

FpgaDeviceInfoList: TypeAlias = list["capo_ec2.types.fpga_device_info.FpgaDeviceInfo"]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> FpgaDeviceInfoList:
    import capo_ec2.types.fpga_device_info

    out: FpgaDeviceInfoList = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.fpga_device_info._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> FpgaDeviceInfoList:
    import capo_ec2.types.fpga_device_info

    out: FpgaDeviceInfoList = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.fpga_device_info._deserialize_ec2_query(child))
    return out
