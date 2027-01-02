"""Generated from Smithy shape ``com.amazonaws.quicksight#DnsResolverList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.i_pv4_address

DnsResolverList: TypeAlias = list["capo_quicksight.types.i_pv4_address.IPv4Address"]


# --- restJson1 ser/de ---
def _serialize_json(value: DnsResolverList) -> list:
    return list(value)


def _deserialize_json(data: list) -> DnsResolverList:
    return [item for item in data if item is not None]
