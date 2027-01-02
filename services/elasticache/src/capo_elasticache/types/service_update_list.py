"""Generated from Smithy shape ``com.amazonaws.elasticache#ServiceUpdateList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elasticache._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elasticache.types.service_update

ServiceUpdateList: TypeAlias = list[
    "capo_elasticache.types.service_update.ServiceUpdate"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ServiceUpdateList:
    import capo_elasticache.types.service_update

    out: ServiceUpdateList = []
    for child in el.findall("ServiceUpdate"):
        out.append(capo_elasticache.types.service_update._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> ServiceUpdateList:
    import capo_elasticache.types.service_update

    out: ServiceUpdateList = []
    for child in parent.findall(tag):
        out.append(capo_elasticache.types.service_update._deserialize_query(child))
    return out
