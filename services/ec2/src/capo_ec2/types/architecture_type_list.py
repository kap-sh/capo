"""Generated from Smithy shape ``com.amazonaws.ec2#ArchitectureTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.architecture_type

ArchitectureTypeList: TypeAlias = list[
    "capo_ec2.types.architecture_type.ArchitectureType"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> ArchitectureTypeList:
    import capo_ec2.types.architecture_type

    out: ArchitectureTypeList = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.architecture_type._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> ArchitectureTypeList:
    import capo_ec2.types.architecture_type

    out: ArchitectureTypeList = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.architecture_type._deserialize_ec2_query(child))
    return out
