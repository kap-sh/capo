"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#SourceNatIpv6Prefixes``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elastic_load_balancing_v2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_load_balancing_v2.types.source_nat_ipv6_prefix

SourceNatIpv6Prefixes: TypeAlias = list[
    "capo_elastic_load_balancing_v2.types.source_nat_ipv6_prefix.SourceNatIpv6Prefix"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> SourceNatIpv6Prefixes:
    out: SourceNatIpv6Prefixes = []
    for child in el.findall("member"):
        out.append(str(child.text or ""))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> SourceNatIpv6Prefixes:
    out: SourceNatIpv6Prefixes = []
    for child in parent.findall(tag):
        out.append(str(child.text or ""))
    return out
