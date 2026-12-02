"""Generated from Smithy shape ``com.amazonaws.quicksight#KnowledgeBaseRefreshScheduleList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.knowledge_base_refresh_schedule_summary

KnowledgeBaseRefreshScheduleList: TypeAlias = list[
    "capo_quicksight.types.knowledge_base_refresh_schedule_summary.KnowledgeBaseRefreshScheduleSummary"
]


# --- restJson1 ser/de ---
def serialize_json(value: KnowledgeBaseRefreshScheduleList) -> list:
    import capo_quicksight.types.knowledge_base_refresh_schedule_summary

    out: list = []
    for item in value:
        out.append(
            capo_quicksight.types.knowledge_base_refresh_schedule_summary.serialize_json(
                item
            )
        )
    return out


def deserialize_json(data: list) -> KnowledgeBaseRefreshScheduleList:
    import capo_quicksight.types.knowledge_base_refresh_schedule_summary

    out: KnowledgeBaseRefreshScheduleList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_quicksight.types.knowledge_base_refresh_schedule_summary.deserialize_json(
                item
            )
        )
    return out
