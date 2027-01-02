"""Generated from Smithy shape ``com.amazonaws.entityresolution#FailedRecordsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_entityresolution.types.failed_record

FailedRecordsList: TypeAlias = list[
    "capo_entityresolution.types.failed_record.FailedRecord"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FailedRecordsList:
    import capo_entityresolution.types.failed_record

    out: FailedRecordsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_entityresolution.types.failed_record._deserialize_json(item))
    return out
