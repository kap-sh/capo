"""Generated from Smithy shape ``com.amazonaws.entityresolution#MatchedRecordsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_entityresolution.types.matched_record

MatchedRecordsList: TypeAlias = list[
    "capo_entityresolution.types.matched_record.MatchedRecord"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MatchedRecordsList:
    import capo_entityresolution.types.matched_record

    out: MatchedRecordsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_entityresolution.types.matched_record._deserialize_json(item))
    return out
