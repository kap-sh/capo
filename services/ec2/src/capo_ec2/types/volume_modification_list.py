"""Generated from Smithy shape ``com.amazonaws.ec2#VolumeModificationList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.volume_modification

VolumeModificationList: TypeAlias = list[
    "capo_ec2.types.volume_modification.VolumeModification"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> VolumeModificationList:
    import capo_ec2.types.volume_modification

    out: VolumeModificationList = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.volume_modification._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> VolumeModificationList:
    import capo_ec2.types.volume_modification

    out: VolumeModificationList = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.volume_modification._deserialize_ec2_query(child))
    return out
