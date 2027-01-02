"""Generated from Smithy shape ``com.amazonaws.directoryservicedata#GroupSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_directory_service_data.types.group_summary

GroupSummaryList: TypeAlias = list[
    "capo_directory_service_data.types.group_summary.GroupSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> GroupSummaryList:
    import capo_directory_service_data.types.group_summary

    out: GroupSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_directory_service_data.types.group_summary._deserialize_json(item)
        )
    return out
