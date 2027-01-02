"""Generated from Smithy shape ``com.amazonaws.panorama#NtpServerList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_panorama.types.ip_address_or_server_name

NtpServerList: TypeAlias = list[
    "capo_panorama.types.ip_address_or_server_name.IpAddressOrServerName"
]


# --- restJson1 ser/de ---
def _serialize_json(value: NtpServerList) -> list:
    return list(value)


def _deserialize_json(data: list) -> NtpServerList:
    return [item for item in data if item is not None]
