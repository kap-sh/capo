"""Generated from Smithy shape ``com.amazonaws.inspector2#CisAccountIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector2.types.account_id

CisAccountIdList: TypeAlias = list["capo_inspector2.types.account_id.AccountId"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CisAccountIdList:
    return [item for item in data if item is not None]
