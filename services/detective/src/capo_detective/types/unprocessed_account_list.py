"""Generated from Smithy shape ``com.amazonaws.detective#UnprocessedAccountList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_detective.types.unprocessed_account

UnprocessedAccountList: TypeAlias = list[
    "capo_detective.types.unprocessed_account.UnprocessedAccount"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> UnprocessedAccountList:
    import capo_detective.types.unprocessed_account

    out: UnprocessedAccountList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_detective.types.unprocessed_account._deserialize_json(item))
    return out
