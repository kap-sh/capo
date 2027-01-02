"""Generated from Smithy shape ``com.amazonaws.ec2#InstanceTypeInfoFromInstanceRequirementsSet``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.instance_type_info_from_instance_requirements

InstanceTypeInfoFromInstanceRequirementsSet: TypeAlias = list[
    "capo_ec2.types.instance_type_info_from_instance_requirements.InstanceTypeInfoFromInstanceRequirements"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> InstanceTypeInfoFromInstanceRequirementsSet:
    import capo_ec2.types.instance_type_info_from_instance_requirements

    out: InstanceTypeInfoFromInstanceRequirementsSet = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.instance_type_info_from_instance_requirements._deserialize_ec2_query(
                child
            )
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> InstanceTypeInfoFromInstanceRequirementsSet:
    import capo_ec2.types.instance_type_info_from_instance_requirements

    out: InstanceTypeInfoFromInstanceRequirementsSet = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.instance_type_info_from_instance_requirements._deserialize_ec2_query(
                child
            )
        )
    return out
