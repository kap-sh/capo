"""Generated from Smithy shape ``com.amazonaws.pinpointemail#DnsTokenList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint_email.types.dns_token

DnsTokenList: TypeAlias = list["capo_pinpoint_email.types.dns_token.DnsToken"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DnsTokenList:
    return [item for item in data if item is not None]
