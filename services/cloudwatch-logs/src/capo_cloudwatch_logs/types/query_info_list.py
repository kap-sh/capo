"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#QueryInfoList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.query_info

QueryInfoList: TypeAlias = list["capo_cloudwatch_logs.types.query_info.QueryInfo"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> QueryInfoList:
    import capo_cloudwatch_logs.types.query_info

    out: QueryInfoList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudwatch_logs.types.query_info._deserialize_aws_json_1_1(item)
        )
    return out
