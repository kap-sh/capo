"""Generated from Smithy shape ``com.amazonaws.ec2#ClientVpnRouteStatusCode``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

ClientVpnRouteStatusCode: TypeAlias = Literal[
    "creating",
    "active",
    "failed",
    "deleting",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> ClientVpnRouteStatusCode:
    return cast(ClientVpnRouteStatusCode, text)


def deserialize_ec2_query(el: Element) -> ClientVpnRouteStatusCode:
    return from_ec2_query_text(el.text or "")
