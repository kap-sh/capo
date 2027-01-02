"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancing#Limits``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elastic_load_balancing._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_load_balancing.types.limit

Limits: TypeAlias = list["capo_elastic_load_balancing.types.limit.Limit"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> Limits:
    import capo_elastic_load_balancing.types.limit

    out: Limits = []
    for child in el.findall("member"):
        out.append(capo_elastic_load_balancing.types.limit._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> Limits:
    import capo_elastic_load_balancing.types.limit

    out: Limits = []
    for child in parent.findall(tag):
        out.append(capo_elastic_load_balancing.types.limit._deserialize_query(child))
    return out
