"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#TriggerHistoryRecordList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.trigger_history_record

TriggerHistoryRecordList: TypeAlias = list[
    "capo_cloudwatch_logs.types.trigger_history_record.TriggerHistoryRecord"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> TriggerHistoryRecordList:
    import capo_cloudwatch_logs.types.trigger_history_record

    out: TriggerHistoryRecordList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudwatch_logs.types.trigger_history_record._deserialize_aws_json_1_1(
                item
            )
        )
    return out
