"""Generated from Smithy shape ``com.amazonaws.ec2#InstanceStatusDetailsList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.instance_status_details

InstanceStatusDetailsList: TypeAlias = list[
    "capo_ec2.types.instance_status_details.InstanceStatusDetails"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> InstanceStatusDetailsList:
    import capo_ec2.types.instance_status_details

    out: InstanceStatusDetailsList = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.instance_status_details._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> InstanceStatusDetailsList:
    import capo_ec2.types.instance_status_details

    out: InstanceStatusDetailsList = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.instance_status_details._deserialize_ec2_query(child))
    return out
