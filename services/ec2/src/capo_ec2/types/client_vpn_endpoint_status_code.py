"""Generated from Smithy shape ``com.amazonaws.ec2#ClientVpnEndpointStatusCode``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

ClientVpnEndpointStatusCode: TypeAlias = Literal[
    "pending-associate",
    "available",
    "deleting",
    "deleted",
    "pending",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> ClientVpnEndpointStatusCode:
    return cast(ClientVpnEndpointStatusCode, text)


def _deserialize_ec2_query(el: Element) -> ClientVpnEndpointStatusCode:
    return _from_ec2_query_text(el.text or "")
