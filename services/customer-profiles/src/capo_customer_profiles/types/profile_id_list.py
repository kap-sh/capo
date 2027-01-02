"""Generated from Smithy shape ``com.amazonaws.customerprofiles#ProfileIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_customer_profiles.types.uuid

ProfileIdList: TypeAlias = list["capo_customer_profiles.types.uuid.uuid"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ProfileIdList:
    return [item for item in data if item is not None]
