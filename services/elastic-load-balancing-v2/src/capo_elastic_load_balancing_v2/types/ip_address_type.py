"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#IpAddressType``."""

from typing import Literal, TypeAlias, cast

from capo_elastic_load_balancing_v2._protocol.xml import Element

IpAddressType: TypeAlias = Literal[
    "ipv4",
    "dualstack",
    "dualstack-without-public-ipv4",
]


# --- awsQuery ser/de ---
def _to_query_text(value: IpAddressType) -> str:
    return value


def _from_query_text(text: str) -> IpAddressType:
    return cast(IpAddressType, text)


def _serialize_query(
    value: IpAddressType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> IpAddressType:
    return _from_query_text(el.text or "")
