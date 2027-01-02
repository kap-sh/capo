"""Generated from Smithy shape ``com.amazonaws.dynamodb#UpdateKinesisStreamingDestinationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dynamodb.types.destination_status
    import capo_dynamodb.types.stream_arn
    import capo_dynamodb.types.table_name
    import capo_dynamodb.types.update_kinesis_streaming_configuration


class UpdateKinesisStreamingDestinationOutput(TypedDict, closed=True):
    table_name: NotRequired["capo_dynamodb.types.table_name.TableName"]
    """<p>The table name for the Kinesis streaming destination output.</p>"""
    stream_arn: NotRequired["capo_dynamodb.types.stream_arn.StreamArn"]
    """<p>The ARN for the Kinesis stream input.</p>"""
    destination_status: NotRequired[
        "capo_dynamodb.types.destination_status.DestinationStatus"
    ]
    """<p>The status of the attempt to update the Kinesis streaming destination output.</p>"""
    update_kinesis_streaming_configuration: NotRequired[
        "capo_dynamodb.types.update_kinesis_streaming_configuration.UpdateKinesisStreamingConfiguration"
    ]
    """<p>The command to update the Kinesis streaming destination configuration.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> UpdateKinesisStreamingDestinationOutput:
    out: UpdateKinesisStreamingDestinationOutput = {}  # type: ignore[typeddict-item]
    if data.get("TableName") is not None:
        out["table_name"] = data["TableName"]
    if data.get("StreamArn") is not None:
        out["stream_arn"] = data["StreamArn"]
    if data.get("DestinationStatus") is not None:
        import capo_dynamodb.types.destination_status

        out["destination_status"] = (
            capo_dynamodb.types.destination_status._deserialize_aws_json_1_0(
                data["DestinationStatus"]
            )
        )
    if data.get("UpdateKinesisStreamingConfiguration") is not None:
        import capo_dynamodb.types.update_kinesis_streaming_configuration

        out["update_kinesis_streaming_configuration"] = (
            capo_dynamodb.types.update_kinesis_streaming_configuration._deserialize_aws_json_1_0(
                data["UpdateKinesisStreamingConfiguration"]
            )
        )
    return out
