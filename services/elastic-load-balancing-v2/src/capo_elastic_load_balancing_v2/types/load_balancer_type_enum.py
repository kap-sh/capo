"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#LoadBalancerTypeEnum``."""

from typing import Literal, TypeAlias, cast

from capo_elastic_load_balancing_v2._protocol.xml import Element

LoadBalancerTypeEnum: TypeAlias = Literal[
    "application",
    "network",
    "gateway",
]


# --- awsQuery ser/de ---
def _to_query_text(value: LoadBalancerTypeEnum) -> str:
    return value


def _from_query_text(text: str) -> LoadBalancerTypeEnum:
    return cast(LoadBalancerTypeEnum, text)


def _serialize_query(
    value: LoadBalancerTypeEnum, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> LoadBalancerTypeEnum:
    return _from_query_text(el.text or "")
