"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#TagDescriptions``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elastic_load_balancing_v2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_load_balancing_v2.types.tag_description

TagDescriptions: TypeAlias = list[
    "capo_elastic_load_balancing_v2.types.tag_description.TagDescription"
]


# --- awsQuery ser/de ---
def deserialize_query(el: Element) -> TagDescriptions:
    import capo_elastic_load_balancing_v2.types.tag_description

    out: TagDescriptions = []
    for child in el.findall("member"):
        out.append(
            capo_elastic_load_balancing_v2.types.tag_description.deserialize_query(
                child
            )
        )
    return out


def deserialize_query_flat(parent: Element, tag: str) -> TagDescriptions:
    import capo_elastic_load_balancing_v2.types.tag_description

    out: TagDescriptions = []
    for child in parent.findall(tag):
        out.append(
            capo_elastic_load_balancing_v2.types.tag_description.deserialize_query(
                child
            )
        )
    return out
