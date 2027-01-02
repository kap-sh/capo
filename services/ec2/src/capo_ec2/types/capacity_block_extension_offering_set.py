"""Generated from Smithy shape ``com.amazonaws.ec2#CapacityBlockExtensionOfferingSet``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.capacity_block_extension_offering

CapacityBlockExtensionOfferingSet: TypeAlias = list[
    "capo_ec2.types.capacity_block_extension_offering.CapacityBlockExtensionOffering"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> CapacityBlockExtensionOfferingSet:
    import capo_ec2.types.capacity_block_extension_offering

    out: CapacityBlockExtensionOfferingSet = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.capacity_block_extension_offering._deserialize_ec2_query(
                child
            )
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> CapacityBlockExtensionOfferingSet:
    import capo_ec2.types.capacity_block_extension_offering

    out: CapacityBlockExtensionOfferingSet = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.capacity_block_extension_offering._deserialize_ec2_query(
                child
            )
        )
    return out
