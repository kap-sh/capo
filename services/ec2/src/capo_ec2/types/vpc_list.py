"""Generated from Smithy shape ``com.amazonaws.ec2#VpcList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.vpc

VpcList: TypeAlias = list["capo_ec2.types.vpc.Vpc"]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> VpcList:
    import capo_ec2.types.vpc

    out: VpcList = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.vpc._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> VpcList:
    import capo_ec2.types.vpc

    out: VpcList = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.vpc._deserialize_ec2_query(child))
    return out
