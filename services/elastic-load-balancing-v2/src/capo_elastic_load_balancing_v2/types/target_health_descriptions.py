"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#TargetHealthDescriptions``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elastic_load_balancing_v2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_load_balancing_v2.types.target_health_description

TargetHealthDescriptions: TypeAlias = list[
    "capo_elastic_load_balancing_v2.types.target_health_description.TargetHealthDescription"
]


# --- awsQuery ser/de ---
def deserialize_query(el: Element) -> TargetHealthDescriptions:
    import capo_elastic_load_balancing_v2.types.target_health_description

    out: TargetHealthDescriptions = []
    for child in el.findall("member"):
        out.append(
            capo_elastic_load_balancing_v2.types.target_health_description.deserialize_query(
                child
            )
        )
    return out


def deserialize_query_flat(parent: Element, tag: str) -> TargetHealthDescriptions:
    import capo_elastic_load_balancing_v2.types.target_health_description

    out: TargetHealthDescriptions = []
    for child in parent.findall(tag):
        out.append(
            capo_elastic_load_balancing_v2.types.target_health_description.deserialize_query(
                child
            )
        )
    return out
