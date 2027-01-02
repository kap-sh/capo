"""Generated from Smithy shape ``com.amazonaws.elasticache#IpDiscovery``."""

from typing import Literal, TypeAlias, cast

from capo_elasticache._protocol.xml import Element

IpDiscovery: TypeAlias = Literal[
    "ipv4",
    "ipv6",
]


# --- awsQuery ser/de ---
def _to_query_text(value: IpDiscovery) -> str:
    return value


def _from_query_text(text: str) -> IpDiscovery:
    return cast(IpDiscovery, text)


def _serialize_query(
    value: IpDiscovery, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> IpDiscovery:
    return _from_query_text(el.text or "")
