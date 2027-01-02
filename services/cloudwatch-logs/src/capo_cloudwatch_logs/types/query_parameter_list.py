"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#QueryParameterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.query_parameter

QueryParameterList: TypeAlias = list[
    "capo_cloudwatch_logs.types.query_parameter.QueryParameter"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: QueryParameterList) -> list:
    import capo_cloudwatch_logs.types.query_parameter

    out: list = []
    for item in value:
        out.append(
            capo_cloudwatch_logs.types.query_parameter._serialize_aws_json_1_1(item)
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> QueryParameterList:
    import capo_cloudwatch_logs.types.query_parameter

    out: QueryParameterList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudwatch_logs.types.query_parameter._deserialize_aws_json_1_1(item)
        )
    return out
