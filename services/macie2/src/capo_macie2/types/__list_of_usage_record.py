"""Generated from Smithy shape ``com.amazonaws.macie2#__listOfUsageRecord``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_macie2.types.usage_record

__listOfUsageRecord: TypeAlias = list["capo_macie2.types.usage_record.UsageRecord"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfUsageRecord:
    import capo_macie2.types.usage_record

    out: __listOfUsageRecord = []
    for item in data:
        if item is None:
            continue
        out.append(capo_macie2.types.usage_record._deserialize_json(item))
    return out
