"""Generated from Smithy shape ``com.amazonaws.ec2#ClientVpnAuthorizationRuleStatusCode``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

ClientVpnAuthorizationRuleStatusCode: TypeAlias = Literal[
    "authorizing",
    "active",
    "failed",
    "revoking",
]


# --- ec2Query ser/de ---
def from_ec2_query_text(text: str) -> ClientVpnAuthorizationRuleStatusCode:
    return cast(ClientVpnAuthorizationRuleStatusCode, text)


def deserialize_ec2_query(el: Element) -> ClientVpnAuthorizationRuleStatusCode:
    return from_ec2_query_text(el.text or "")
