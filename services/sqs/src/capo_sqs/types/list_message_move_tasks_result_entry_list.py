"""Generated from Smithy shape ``com.amazonaws.sqs#ListMessageMoveTasksResultEntryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sqs.types.list_message_move_tasks_result_entry

ListMessageMoveTasksResultEntryList: TypeAlias = list[
    "capo_sqs.types.list_message_move_tasks_result_entry.ListMessageMoveTasksResultEntry"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ListMessageMoveTasksResultEntryList:
    import capo_sqs.types.list_message_move_tasks_result_entry

    out: ListMessageMoveTasksResultEntryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sqs.types.list_message_move_tasks_result_entry._deserialize_aws_json_1_0(
                item
            )
        )
    return out
