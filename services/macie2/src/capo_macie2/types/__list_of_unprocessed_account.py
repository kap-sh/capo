"""Generated from Smithy shape ``com.amazonaws.macie2#__listOfUnprocessedAccount``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_macie2.types.unprocessed_account

__listOfUnprocessedAccount: TypeAlias = list[
    "capo_macie2.types.unprocessed_account.UnprocessedAccount"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfUnprocessedAccount:
    import capo_macie2.types.unprocessed_account

    out: __listOfUnprocessedAccount = []
    for item in data:
        if item is None:
            continue
        out.append(capo_macie2.types.unprocessed_account._deserialize_json(item))
    return out
