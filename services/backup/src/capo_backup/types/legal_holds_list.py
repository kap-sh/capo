"""Generated from Smithy shape ``com.amazonaws.backup#LegalHoldsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_backup.types.legal_hold

LegalHoldsList: TypeAlias = list["capo_backup.types.legal_hold.LegalHold"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> LegalHoldsList:
    import capo_backup.types.legal_hold

    out: LegalHoldsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_backup.types.legal_hold._deserialize_json(item))
    return out
