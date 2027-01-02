"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#EnforceSecurityGroupInboundRulesOnPrivateLinkTrafficEnum``."""

from typing import Literal, TypeAlias, cast

from capo_elastic_load_balancing_v2._protocol.xml import Element

EnforceSecurityGroupInboundRulesOnPrivateLinkTrafficEnum: TypeAlias = Literal[
    "on",
    "off",
]


# --- awsQuery ser/de ---
def _to_query_text(
    value: EnforceSecurityGroupInboundRulesOnPrivateLinkTrafficEnum,
) -> str:
    return value


def _from_query_text(
    text: str,
) -> EnforceSecurityGroupInboundRulesOnPrivateLinkTrafficEnum:
    return cast(EnforceSecurityGroupInboundRulesOnPrivateLinkTrafficEnum, text)


def _serialize_query(
    value: EnforceSecurityGroupInboundRulesOnPrivateLinkTrafficEnum,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(
    el: Element,
) -> EnforceSecurityGroupInboundRulesOnPrivateLinkTrafficEnum:
    return _from_query_text(el.text or "")
