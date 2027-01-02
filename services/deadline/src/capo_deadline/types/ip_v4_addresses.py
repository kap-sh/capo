"""Generated from Smithy shape ``com.amazonaws.deadline#IpV4Addresses``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.ip_v4_address

IpV4Addresses: TypeAlias = list["capo_deadline.types.ip_v4_address.IpV4Address"]


# --- restJson1 ser/de ---
def _serialize_json(value: IpV4Addresses) -> list:
    return list(value)


def _deserialize_json(data: list) -> IpV4Addresses:
    return [item for item in data if item is not None]
