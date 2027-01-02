"""Generated from Smithy shape ``com.amazonaws.assurance#TaskHistoryEntryList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.task_history_entry

TaskHistoryEntryList: TypeAlias = list[
    "capo_assurance.types.task_history_entry.TaskHistoryEntry"
]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> TaskHistoryEntryList:
    import capo_assurance.types.task_history_entry

    out: TaskHistoryEntryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_assurance.types.task_history_entry._deserialize_cbor(item))
    return out


def _redact_sensitive(value: TaskHistoryEntryList) -> list[Any]:
    import capo_assurance.types.task_history_entry

    return [
        capo_assurance.types.task_history_entry._redact_sensitive(item)
        for item in value
    ]
