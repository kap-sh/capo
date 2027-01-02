"""Generated from Smithy shape ``com.amazonaws.licensemanagerusersubscriptions#IpV6List``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_license_manager_user_subscriptions.types.ip_v6

IpV6List: TypeAlias = list["capo_license_manager_user_subscriptions.types.ip_v6.IpV6"]


# --- restJson1 ser/de ---
def _serialize_json(value: IpV6List) -> list:
    return list(value)


def _deserialize_json(data: list) -> IpV6List:
    return [item for item in data if item is not None]
