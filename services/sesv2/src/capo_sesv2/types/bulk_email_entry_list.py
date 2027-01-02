"""Generated from Smithy shape ``com.amazonaws.sesv2#BulkEmailEntryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sesv2.types.bulk_email_entry

BulkEmailEntryList: TypeAlias = list["capo_sesv2.types.bulk_email_entry.BulkEmailEntry"]


# --- restJson1 ser/de ---
def _serialize_json(value: BulkEmailEntryList) -> list:
    import capo_sesv2.types.bulk_email_entry

    out: list = []
    for item in value:
        out.append(capo_sesv2.types.bulk_email_entry._serialize_json(item))
    return out
