"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#LoadBalancerAttributes``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elastic_load_balancing_v2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_load_balancing_v2.types.load_balancer_attribute

LoadBalancerAttributes: TypeAlias = list[
    "capo_elastic_load_balancing_v2.types.load_balancer_attribute.LoadBalancerAttribute"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: LoadBalancerAttributes, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_elastic_load_balancing_v2.types.load_balancer_attribute

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_elastic_load_balancing_v2.types.load_balancer_attribute._serialize_query(
            item, pairs, f"{prefix}.member.{n}"
        )


def _deserialize_query(el: Element) -> LoadBalancerAttributes:
    import capo_elastic_load_balancing_v2.types.load_balancer_attribute

    out: LoadBalancerAttributes = []
    for child in el.findall("member"):
        out.append(
            capo_elastic_load_balancing_v2.types.load_balancer_attribute._deserialize_query(
                child
            )
        )
    return out


def _serialize_query_flat(
    value: LoadBalancerAttributes, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_elastic_load_balancing_v2.types.load_balancer_attribute

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_elastic_load_balancing_v2.types.load_balancer_attribute._serialize_query(
            item, pairs, f"{prefix}.{n}"
        )


def _deserialize_query_flat(parent: Element, tag: str) -> LoadBalancerAttributes:
    import capo_elastic_load_balancing_v2.types.load_balancer_attribute

    out: LoadBalancerAttributes = []
    for child in parent.findall(tag):
        out.append(
            capo_elastic_load_balancing_v2.types.load_balancer_attribute._deserialize_query(
                child
            )
        )
    return out
