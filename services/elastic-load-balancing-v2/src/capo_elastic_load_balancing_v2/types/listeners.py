"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#Listeners``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elastic_load_balancing_v2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_load_balancing_v2.types.listener

Listeners: TypeAlias = list["capo_elastic_load_balancing_v2.types.listener.Listener"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> Listeners:
    import capo_elastic_load_balancing_v2.types.listener

    out: Listeners = []
    for child in el.findall("member"):
        out.append(
            capo_elastic_load_balancing_v2.types.listener._deserialize_query(child)
        )
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> Listeners:
    import capo_elastic_load_balancing_v2.types.listener

    out: Listeners = []
    for child in parent.findall(tag):
        out.append(
            capo_elastic_load_balancing_v2.types.listener._deserialize_query(child)
        )
    return out
