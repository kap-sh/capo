"""Generated from Smithy shape ``com.amazonaws.ec2#VolumeStatusDetailsList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.volume_status_details

VolumeStatusDetailsList: TypeAlias = list[
    "capo_ec2.types.volume_status_details.VolumeStatusDetails"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> VolumeStatusDetailsList:
    import capo_ec2.types.volume_status_details

    out: VolumeStatusDetailsList = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.volume_status_details._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> VolumeStatusDetailsList:
    import capo_ec2.types.volume_status_details

    out: VolumeStatusDetailsList = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.volume_status_details._deserialize_ec2_query(child))
    return out
