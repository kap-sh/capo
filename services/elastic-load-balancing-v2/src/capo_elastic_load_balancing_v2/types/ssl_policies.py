"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#SslPolicies``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elastic_load_balancing_v2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_load_balancing_v2.types.ssl_policy

SslPolicies: TypeAlias = list[
    "capo_elastic_load_balancing_v2.types.ssl_policy.SslPolicy"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> SslPolicies:
    import capo_elastic_load_balancing_v2.types.ssl_policy

    out: SslPolicies = []
    for child in el.findall("member"):
        out.append(
            capo_elastic_load_balancing_v2.types.ssl_policy._deserialize_query(child)
        )
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> SslPolicies:
    import capo_elastic_load_balancing_v2.types.ssl_policy

    out: SslPolicies = []
    for child in parent.findall(tag):
        out.append(
            capo_elastic_load_balancing_v2.types.ssl_policy._deserialize_query(child)
        )
    return out
