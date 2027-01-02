"""Generated from Smithy shape ``com.amazonaws.guardduty#UnprocessedAccounts``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.unprocessed_account

UnprocessedAccounts: TypeAlias = list[
    "capo_guardduty.types.unprocessed_account.UnprocessedAccount"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> UnprocessedAccounts:
    import capo_guardduty.types.unprocessed_account

    out: UnprocessedAccounts = []
    for item in data:
        if item is None:
            continue
        out.append(capo_guardduty.types.unprocessed_account._deserialize_json(item))
    return out
