"""Generated from Smithy shape ``com.amazonaws.dynamodb#DescribeKinesisStreamingDestinationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dynamodb.types.kinesis_data_stream_destinations
    import capo_dynamodb.types.table_name


class DescribeKinesisStreamingDestinationOutput(TypedDict, closed=True):
    table_name: NotRequired["capo_dynamodb.types.table_name.TableName"]
    """<p>The name of the table being described.</p>"""
    kinesis_data_stream_destinations: NotRequired[
        "capo_dynamodb.types.kinesis_data_stream_destinations.KinesisDataStreamDestinations"
    ]
    """<p>The list of replica structures for the table being described.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DescribeKinesisStreamingDestinationOutput:
    out: DescribeKinesisStreamingDestinationOutput = {}  # type: ignore[typeddict-item]
    if data.get("TableName") is not None:
        out["table_name"] = data["TableName"]
    if data.get("KinesisDataStreamDestinations") is not None:
        import capo_dynamodb.types.kinesis_data_stream_destinations

        out["kinesis_data_stream_destinations"] = (
            capo_dynamodb.types.kinesis_data_stream_destinations._deserialize_aws_json_1_0(
                data["KinesisDataStreamDestinations"]
            )
        )
    return out
