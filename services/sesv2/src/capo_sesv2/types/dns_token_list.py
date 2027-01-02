"""Generated from Smithy shape ``com.amazonaws.sesv2#DnsTokenList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sesv2.types.dns_token

DnsTokenList: TypeAlias = list["capo_sesv2.types.dns_token.DnsToken"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DnsTokenList:
    return [item for item in data if item is not None]
