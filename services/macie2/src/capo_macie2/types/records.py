"""Generated from Smithy shape ``com.amazonaws.macie2#Records``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_macie2.types.record

Records: TypeAlias = list["capo_macie2.types.record.Record"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Records:
    import capo_macie2.types.record

    out: Records = []
    for item in data:
        if item is None:
            continue
        out.append(capo_macie2.types.record._deserialize_json(item))
    return out
