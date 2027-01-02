"""Generated from Smithy shape ``com.amazonaws.elasticache#NetworkTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elasticache._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elasticache.types.network_type

NetworkTypeList: TypeAlias = list["capo_elasticache.types.network_type.NetworkType"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> NetworkTypeList:
    import capo_elasticache.types.network_type

    out: NetworkTypeList = []
    for child in el.findall("member"):
        out.append(capo_elasticache.types.network_type._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> NetworkTypeList:
    import capo_elasticache.types.network_type

    out: NetworkTypeList = []
    for child in parent.findall(tag):
        out.append(capo_elasticache.types.network_type._deserialize_query(child))
    return out
