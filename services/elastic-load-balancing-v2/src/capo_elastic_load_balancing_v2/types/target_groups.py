"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#TargetGroups``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elastic_load_balancing_v2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_load_balancing_v2.types.target_group

TargetGroups: TypeAlias = list[
    "capo_elastic_load_balancing_v2.types.target_group.TargetGroup"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> TargetGroups:
    import capo_elastic_load_balancing_v2.types.target_group

    out: TargetGroups = []
    for child in el.findall("member"):
        out.append(
            capo_elastic_load_balancing_v2.types.target_group._deserialize_query(child)
        )
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> TargetGroups:
    import capo_elastic_load_balancing_v2.types.target_group

    out: TargetGroups = []
    for child in parent.findall(tag):
        out.append(
            capo_elastic_load_balancing_v2.types.target_group._deserialize_query(child)
        )
    return out
