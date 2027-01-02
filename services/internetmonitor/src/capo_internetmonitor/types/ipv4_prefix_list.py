"""Generated from Smithy shape ``com.amazonaws.internetmonitor#Ipv4PrefixList``."""

from typing import TypeAlias

Ipv4PrefixList: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Ipv4PrefixList:
    return [item for item in data if item is not None]
