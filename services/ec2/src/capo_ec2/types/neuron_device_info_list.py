"""Generated from Smithy shape ``com.amazonaws.ec2#NeuronDeviceInfoList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.neuron_device_info

NeuronDeviceInfoList: TypeAlias = list[
    "capo_ec2.types.neuron_device_info.NeuronDeviceInfo"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> NeuronDeviceInfoList:
    import capo_ec2.types.neuron_device_info

    out: NeuronDeviceInfoList = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.neuron_device_info._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> NeuronDeviceInfoList:
    import capo_ec2.types.neuron_device_info

    out: NeuronDeviceInfoList = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.neuron_device_info._deserialize_ec2_query(child))
    return out
