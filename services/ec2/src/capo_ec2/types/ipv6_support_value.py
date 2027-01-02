"""Generated from Smithy shape ``com.amazonaws.ec2#Ipv6SupportValue``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

Ipv6SupportValue: TypeAlias = Literal[
    "enable",
    "disable",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: Ipv6SupportValue) -> str:
    return value


def _from_ec2_query_text(text: str) -> Ipv6SupportValue:
    return cast(Ipv6SupportValue, text)


def _serialize_ec2_query(
    value: Ipv6SupportValue, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))


def _deserialize_ec2_query(el: Element) -> Ipv6SupportValue:
    return _from_ec2_query_text(el.text or "")
