"""Generated from Smithy shape ``com.amazonaws.drs#AccountIDs``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_drs.types.account_id

AccountIDs: TypeAlias = list["capo_drs.types.account_id.AccountID"]


# --- restJson1 ser/de ---
def _serialize_json(value: AccountIDs) -> list:
    return list(value)
