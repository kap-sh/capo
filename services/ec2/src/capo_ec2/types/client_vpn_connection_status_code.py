"""Generated from Smithy shape ``com.amazonaws.ec2#ClientVpnConnectionStatusCode``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

ClientVpnConnectionStatusCode: TypeAlias = Literal[
    "active",
    "failed-to-terminate",
    "terminating",
    "terminated",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> ClientVpnConnectionStatusCode:
    return cast(ClientVpnConnectionStatusCode, text)


def _deserialize_ec2_query(el: Element) -> ClientVpnConnectionStatusCode:
    return _from_ec2_query_text(el.text or "")
