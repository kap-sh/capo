"""Generated from Smithy shape ``com.amazonaws.ec2#LaunchTemplateBlockDeviceMappingList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.launch_template_block_device_mapping

LaunchTemplateBlockDeviceMappingList: TypeAlias = list[
    "capo_ec2.types.launch_template_block_device_mapping.LaunchTemplateBlockDeviceMapping"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> LaunchTemplateBlockDeviceMappingList:
    import capo_ec2.types.launch_template_block_device_mapping

    out: LaunchTemplateBlockDeviceMappingList = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.launch_template_block_device_mapping._deserialize_ec2_query(
                child
            )
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> LaunchTemplateBlockDeviceMappingList:
    import capo_ec2.types.launch_template_block_device_mapping

    out: LaunchTemplateBlockDeviceMappingList = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.launch_template_block_device_mapping._deserialize_ec2_query(
                child
            )
        )
    return out
