"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#ProtocolEnum``."""

from typing import Literal, TypeAlias, cast

from capo_elastic_load_balancing_v2._protocol.xml import Element

ProtocolEnum: TypeAlias = Literal[
    "HTTP",
    "HTTPS",
    "TCP",
    "TLS",
    "UDP",
    "TCP_UDP",
    "GENEVE",
    "QUIC",
    "TCP_QUIC",
]


# --- awsQuery ser/de ---
def _to_query_text(value: ProtocolEnum) -> str:
    return value


def _from_query_text(text: str) -> ProtocolEnum:
    return cast(ProtocolEnum, text)


def _serialize_query(
    value: ProtocolEnum, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> ProtocolEnum:
    return _from_query_text(el.text or "")
