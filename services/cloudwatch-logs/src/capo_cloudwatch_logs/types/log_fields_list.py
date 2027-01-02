"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#LogFieldsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.log_fields_list_item

LogFieldsList: TypeAlias = list[
    "capo_cloudwatch_logs.types.log_fields_list_item.LogFieldsListItem"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> LogFieldsList:
    import capo_cloudwatch_logs.types.log_fields_list_item

    out: LogFieldsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudwatch_logs.types.log_fields_list_item._deserialize_aws_json_1_1(
                item
            )
        )
    return out
