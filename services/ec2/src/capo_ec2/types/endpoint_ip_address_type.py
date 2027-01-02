"""Generated from Smithy shape ``com.amazonaws.ec2#EndpointIpAddressType``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

EndpointIpAddressType: TypeAlias = Literal[
    "ipv4",
    "ipv6",
    "dual-stack",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: EndpointIpAddressType) -> str:
    return value


def _from_ec2_query_text(text: str) -> EndpointIpAddressType:
    return cast(EndpointIpAddressType, text)


def _serialize_ec2_query(
    value: EndpointIpAddressType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> EndpointIpAddressType:
    return _from_ec2_query_text(el.text or "")
