"""Generated from Smithy shape ``com.amazonaws.ec2#Ipv6AddressAttribute``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

Ipv6AddressAttribute: TypeAlias = Literal[
    "public",
    "private",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> Ipv6AddressAttribute:
    return cast(Ipv6AddressAttribute, text)


def _deserialize_ec2_query(el: Element) -> Ipv6AddressAttribute:
    return _from_ec2_query_text(el.text or "")
