"""Generated from Smithy shape ``com.amazonaws.inspector2#ReportTargetAccounts``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector2.types.account_id

ReportTargetAccounts: TypeAlias = list["capo_inspector2.types.account_id.AccountId"]


# --- restJson1 ser/de ---
def _serialize_json(value: ReportTargetAccounts) -> list:
    return list(value)
