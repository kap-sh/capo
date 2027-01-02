"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancing#ListenerDescriptions``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elastic_load_balancing._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_load_balancing.types.listener_description

ListenerDescriptions: TypeAlias = list[
    "capo_elastic_load_balancing.types.listener_description.ListenerDescription"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ListenerDescriptions:
    import capo_elastic_load_balancing.types.listener_description

    out: ListenerDescriptions = []
    for child in el.findall("member"):
        out.append(
            capo_elastic_load_balancing.types.listener_description._deserialize_query(
                child
            )
        )
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> ListenerDescriptions:
    import capo_elastic_load_balancing.types.listener_description

    out: ListenerDescriptions = []
    for child in parent.findall(tag):
        out.append(
            capo_elastic_load_balancing.types.listener_description._deserialize_query(
                child
            )
        )
    return out
