"""Generated from Smithy shape ``com.amazonaws.licensemanagerusersubscriptions#Subnets``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_license_manager_user_subscriptions.types.subnet

Subnets: TypeAlias = list["capo_license_manager_user_subscriptions.types.subnet.Subnet"]


# --- restJson1 ser/de ---
def _serialize_json(value: Subnets) -> list:
    return list(value)


def _deserialize_json(data: list) -> Subnets:
    return [item for item in data if item is not None]
