"""Generated from Smithy shape ``com.amazonaws.customerprofiles#MatchIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_customer_profiles.types.string1_to255

MatchIdList: TypeAlias = list["capo_customer_profiles.types.string1_to255.string1To255"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MatchIdList:
    return [item for item in data if item is not None]
