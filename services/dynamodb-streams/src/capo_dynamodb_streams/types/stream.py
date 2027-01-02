"""Generated from Smithy shape ``com.amazonaws.dynamodbstreams#Stream``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dynamodb_streams.types.stream_arn
    import capo_dynamodb_streams.types.string
    import capo_dynamodb_streams.types.table_name


class Stream(TypedDict, closed=True):
    stream_arn: NotRequired["capo_dynamodb_streams.types.stream_arn.StreamArn"]
    """<p>The Amazon Resource Name (ARN) for the stream.</p>"""
    table_name: NotRequired["capo_dynamodb_streams.types.table_name.TableName"]
    """<p>The DynamoDB table with which the stream is associated.</p>"""
    stream_label: NotRequired["capo_dynamodb_streams.types.string.String"]
    """<p>A timestamp, in ISO 8601 format, for this stream.</p> <p>Note that <code>LatestStreamLabel</code> is not a unique identifier for the stream, because it is possible that a stream from another table might have the same timestamp. However, the combination of the following three elements is guaranteed to be unique:</p> <ul> <li> <p>the Amazon Web Services customer ID.</p> </li> <li> <p>the table name</p> </li> <li> <p>the <code>StreamLabel</code> </p> </li> </ul>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> Stream:
    out: Stream = {}  # type: ignore[typeddict-item]
    if data.get("StreamArn") is not None:
        out["stream_arn"] = data["StreamArn"]
    if data.get("TableName") is not None:
        out["table_name"] = data["TableName"]
    if data.get("StreamLabel") is not None:
        out["stream_label"] = data["StreamLabel"]
    return out
