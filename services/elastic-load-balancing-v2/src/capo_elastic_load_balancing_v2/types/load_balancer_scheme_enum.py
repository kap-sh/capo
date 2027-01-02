"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#LoadBalancerSchemeEnum``."""

from typing import Literal, TypeAlias, cast

from capo_elastic_load_balancing_v2._protocol.xml import Element

LoadBalancerSchemeEnum: TypeAlias = Literal[
    "internet-facing",
    "internal",
]


# --- awsQuery ser/de ---
def _to_query_text(value: LoadBalancerSchemeEnum) -> str:
    return value


def _from_query_text(text: str) -> LoadBalancerSchemeEnum:
    return cast(LoadBalancerSchemeEnum, text)


def _serialize_query(
    value: LoadBalancerSchemeEnum, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> LoadBalancerSchemeEnum:
    return _from_query_text(el.text or "")
