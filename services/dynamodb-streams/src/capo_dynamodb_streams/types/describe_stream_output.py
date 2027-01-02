"""Generated from Smithy shape ``com.amazonaws.dynamodbstreams#DescribeStreamOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dynamodb_streams.types.stream_description


class DescribeStreamOutput(TypedDict, closed=True):
    stream_description: NotRequired[
        "capo_dynamodb_streams.types.stream_description.StreamDescription"
    ]
    """<p>A complete description of the stream, including its creation date and time, the DynamoDB table associated with the stream, the shard IDs within the stream, and the beginning and ending sequence numbers of stream records within the shards.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DescribeStreamOutput:
    out: DescribeStreamOutput = {}  # type: ignore[typeddict-item]
    if data.get("StreamDescription") is not None:
        import capo_dynamodb_streams.types.stream_description

        out["stream_description"] = (
            capo_dynamodb_streams.types.stream_description._deserialize_aws_json_1_0(
                data["StreamDescription"]
            )
        )
    return out
