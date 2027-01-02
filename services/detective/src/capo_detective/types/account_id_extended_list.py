"""Generated from Smithy shape ``com.amazonaws.detective#AccountIdExtendedList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_detective.types.account_id

AccountIdExtendedList: TypeAlias = list["capo_detective.types.account_id.AccountId"]


# --- restJson1 ser/de ---
def _serialize_json(value: AccountIdExtendedList) -> list:
    return list(value)
