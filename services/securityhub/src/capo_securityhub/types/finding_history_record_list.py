"""Generated from Smithy shape ``com.amazonaws.securityhub#FindingHistoryRecordList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.finding_history_record

FindingHistoryRecordList: TypeAlias = list[
    "capo_securityhub.types.finding_history_record.FindingHistoryRecord"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FindingHistoryRecordList:
    import capo_securityhub.types.finding_history_record

    out: FindingHistoryRecordList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.finding_history_record._deserialize_json(item)
        )
    return out
