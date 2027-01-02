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
def _from_ec2_query_text(text: str) -> ClientVpnAuthorizationRuleStatusCode:
    return cast(ClientVpnAuthorizationRuleStatusCode, text)


def _deserialize_ec2_query(el: Element) -> ClientVpnAuthorizationRuleStatusCode:
    return _from_ec2_query_text(el.text or "")
