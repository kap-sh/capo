"""Generated from Smithy shape ``com.amazonaws.sesv2#BulkEmailEntryResultList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sesv2.types.bulk_email_entry_result

BulkEmailEntryResultList: TypeAlias = list[
    "capo_sesv2.types.bulk_email_entry_result.BulkEmailEntryResult"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BulkEmailEntryResultList:
    import capo_sesv2.types.bulk_email_entry_result

    out: BulkEmailEntryResultList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_sesv2.types.bulk_email_entry_result._deserialize_json(item))
    return out
