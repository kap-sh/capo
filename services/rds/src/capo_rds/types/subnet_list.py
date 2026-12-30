"""Generated from Smithy shape ``com.amazonaws.rds#SubnetList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.subnet

SubnetList: TypeAlias = list["capo_rds.types.subnet.Subnet"]


# --- awsQuery ser/de ---
def deserialize_query(el: Element) -> SubnetList:
    import capo_rds.types.subnet

    out: SubnetList = []
    for child in el.findall("Subnet"):
        out.append(capo_rds.types.subnet.deserialize_query(child))
    return out


def deserialize_query_flat(parent: Element, tag: str) -> SubnetList:
    import capo_rds.types.subnet

    out: SubnetList = []
    for child in parent.findall(tag):
        out.append(capo_rds.types.subnet.deserialize_query(child))
    return out
