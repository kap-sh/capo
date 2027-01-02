"""Generated from Smithy shape ``com.amazonaws.cloudwatchevents#RemoveTargetsResultEntryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch_events.types.remove_targets_result_entry

RemoveTargetsResultEntryList: TypeAlias = list[
    "capo_cloudwatch_events.types.remove_targets_result_entry.RemoveTargetsResultEntry"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> RemoveTargetsResultEntryList:
    import capo_cloudwatch_events.types.remove_targets_result_entry

    out: RemoveTargetsResultEntryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudwatch_events.types.remove_targets_result_entry._deserialize_aws_json_1_1(
                item
            )
        )
    return out
