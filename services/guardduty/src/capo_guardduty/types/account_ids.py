"""Generated from Smithy shape ``com.amazonaws.guardduty#AccountIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.account_id

AccountIds: TypeAlias = list["capo_guardduty.types.account_id.AccountId"]


# --- restJson1 ser/de ---
def _serialize_json(value: AccountIds) -> list:
    return list(value)
