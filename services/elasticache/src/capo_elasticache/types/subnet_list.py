"""Generated from Smithy shape ``com.amazonaws.elasticache#SubnetList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elasticache._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elasticache.types.subnet

SubnetList: TypeAlias = list["capo_elasticache.types.subnet.Subnet"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> SubnetList:
    import capo_elasticache.types.subnet

    out: SubnetList = []
    for child in el.findall("Subnet"):
        out.append(capo_elasticache.types.subnet._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> SubnetList:
    import capo_elasticache.types.subnet

    out: SubnetList = []
    for child in parent.findall(tag):
        out.append(capo_elasticache.types.subnet._deserialize_query(child))
    return out
