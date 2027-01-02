"""Generated from Smithy shape ``com.amazonaws.dynamodbstreams#ListStreamsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dynamodb_streams.types.positive_integer_object
    import capo_dynamodb_streams.types.stream_arn
    import capo_dynamodb_streams.types.table_name


class ListStreamsInput(TypedDict, closed=True):
    table_name: NotRequired["capo_dynamodb_streams.types.table_name.TableName"]
    """<p>If this parameter is provided, then only the streams associated with this table name are returned.</p>"""
    limit: NotRequired[
        "capo_dynamodb_streams.types.positive_integer_object.PositiveIntegerObject"
    ]
    """<p>The maximum number of streams to return. The upper limit is 100.</p>"""
    exclusive_start_stream_arn: NotRequired[
        "capo_dynamodb_streams.types.stream_arn.StreamArn"
    ]
    """<p>The ARN (Amazon Resource Name) of the first item that this operation will evaluate. Use the value that was returned for <code>LastEvaluatedStreamArn</code> in the previous operation. </p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ListStreamsInput) -> dict:
    out: dict = {}
    if "table_name" in value:
        out["TableName"] = value["table_name"]
    if "limit" in value:
        out["Limit"] = value["limit"]
    if "exclusive_start_stream_arn" in value:
        out["ExclusiveStartStreamArn"] = value["exclusive_start_stream_arn"]
    return out
