"""Generated from Smithy shape ``com.amazonaws.ec2#ClientVpnEndpointAttributeStatusCode``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

ClientVpnEndpointAttributeStatusCode: TypeAlias = Literal[
    "applying",
    "applied",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> ClientVpnEndpointAttributeStatusCode:
    return cast(ClientVpnEndpointAttributeStatusCode, text)


def deserialize_ec2_query(el: Element) -> ClientVpnEndpointAttributeStatusCode:
    return from_ec2_query_text(el.text or "")
