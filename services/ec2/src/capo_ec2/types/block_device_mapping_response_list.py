"""Generated from Smithy shape ``com.amazonaws.ec2#BlockDeviceMappingResponseList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.block_device_mapping_response

BlockDeviceMappingResponseList: TypeAlias = list[
    "capo_ec2.types.block_device_mapping_response.BlockDeviceMappingResponse"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> BlockDeviceMappingResponseList:
    import capo_ec2.types.block_device_mapping_response

    out: BlockDeviceMappingResponseList = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.block_device_mapping_response._deserialize_ec2_query(child)
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> BlockDeviceMappingResponseList:
    import capo_ec2.types.block_device_mapping_response

    out: BlockDeviceMappingResponseList = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.block_device_mapping_response._deserialize_ec2_query(child)
        )
    return out
