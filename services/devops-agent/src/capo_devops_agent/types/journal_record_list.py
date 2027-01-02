"""Generated from Smithy shape ``com.amazonaws.devopsagent#JournalRecordList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_devops_agent.types.journal_record

JournalRecordList: TypeAlias = list[
    "capo_devops_agent.types.journal_record.JournalRecord"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> JournalRecordList:
    import capo_devops_agent.types.journal_record

    out: JournalRecordList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_devops_agent.types.journal_record._deserialize_json(item))
    return out
