"""Generated from Smithy shape ``com.amazonaws.inspector2#FailedAccountList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector2.types.failed_account

FailedAccountList: TypeAlias = list[
    "capo_inspector2.types.failed_account.FailedAccount"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FailedAccountList:
    import capo_inspector2.types.failed_account

    out: FailedAccountList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_inspector2.types.failed_account._deserialize_json(item))
    return out
