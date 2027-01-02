"""Generated from Smithy shape ``com.amazonaws.networksecuritymanager#TemplateFirewallType``."""

from typing import Literal, TypeAlias, cast

TemplateFirewallType: TypeAlias = Literal[
    "WAF",
    "IGW_FIREWALL",
]


# --- restJson1 ser/de ---
def _serialize_json(value: TemplateFirewallType) -> str:
    return value


def _deserialize_json(data: str) -> TemplateFirewallType:
    return cast(TemplateFirewallType, data)
