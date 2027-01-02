"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#OutputDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.destination_schema
    import capo_kinesis_analytics_v2.types.id
    import capo_kinesis_analytics_v2.types.in_app_stream_name
    import capo_kinesis_analytics_v2.types.kinesis_firehose_output_description
    import capo_kinesis_analytics_v2.types.kinesis_streams_output_description
    import capo_kinesis_analytics_v2.types.lambda_output_description


class OutputDescription(TypedDict, closed=True):
    output_id: NotRequired["capo_kinesis_analytics_v2.types.id.Id"]
    """<p>A unique identifier for the output configuration.</p>"""
    name: NotRequired[
        "capo_kinesis_analytics_v2.types.in_app_stream_name.InAppStreamName"
    ]
    """<p>The name of the in-application stream that is configured as output.</p>"""
    kinesis_streams_output_description: NotRequired[
        "capo_kinesis_analytics_v2.types.kinesis_streams_output_description.KinesisStreamsOutputDescription"
    ]
    """<p>Describes the Kinesis data stream that is configured as the destination where output is written.</p>"""
    kinesis_firehose_output_description: NotRequired[
        "capo_kinesis_analytics_v2.types.kinesis_firehose_output_description.KinesisFirehoseOutputDescription"
    ]
    """<p>Describes the Kinesis Data Firehose delivery stream that is configured as the destination where output is written.</p>"""
    lambda_output_description: NotRequired[
        "capo_kinesis_analytics_v2.types.lambda_output_description.LambdaOutputDescription"
    ]
    """<p>Describes the Lambda function that is configured as the destination where output is written.</p>"""
    destination_schema: NotRequired[
        "capo_kinesis_analytics_v2.types.destination_schema.DestinationSchema"
    ]
    """<p>The data format used for writing data to the destination.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> OutputDescription:
    out: OutputDescription = {}  # type: ignore[typeddict-item]
    if data.get("OutputId") is not None:
        out["output_id"] = data["OutputId"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("KinesisStreamsOutputDescription") is not None:
        import capo_kinesis_analytics_v2.types.kinesis_streams_output_description

        out["kinesis_streams_output_description"] = (
            capo_kinesis_analytics_v2.types.kinesis_streams_output_description._deserialize_aws_json_1_1(
                data["KinesisStreamsOutputDescription"]
            )
        )
    if data.get("KinesisFirehoseOutputDescription") is not None:
        import capo_kinesis_analytics_v2.types.kinesis_firehose_output_description

        out["kinesis_firehose_output_description"] = (
            capo_kinesis_analytics_v2.types.kinesis_firehose_output_description._deserialize_aws_json_1_1(
                data["KinesisFirehoseOutputDescription"]
            )
        )
    if data.get("LambdaOutputDescription") is not None:
        import capo_kinesis_analytics_v2.types.lambda_output_description

        out["lambda_output_description"] = (
            capo_kinesis_analytics_v2.types.lambda_output_description._deserialize_aws_json_1_1(
                data["LambdaOutputDescription"]
            )
        )
    if data.get("DestinationSchema") is not None:
        import capo_kinesis_analytics_v2.types.destination_schema

        out["destination_schema"] = (
            capo_kinesis_analytics_v2.types.destination_schema._deserialize_aws_json_1_1(
                data["DestinationSchema"]
            )
        )
    return out
