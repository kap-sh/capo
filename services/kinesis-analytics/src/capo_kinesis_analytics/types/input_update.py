"""Generated from Smithy shape ``com.amazonaws.kinesisanalytics#InputUpdate``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_analytics.types.id
    import capo_kinesis_analytics.types.in_app_stream_name
    import capo_kinesis_analytics.types.input_parallelism_update
    import capo_kinesis_analytics.types.input_processing_configuration_update
    import capo_kinesis_analytics.types.input_schema_update
    import capo_kinesis_analytics.types.kinesis_firehose_input_update
    import capo_kinesis_analytics.types.kinesis_streams_input_update


class InputUpdate(TypedDict, closed=True):
    input_id: "capo_kinesis_analytics.types.id.Id"
    """<p>Input ID of the application input to be updated.</p>"""
    name_prefix_update: NotRequired[
        "capo_kinesis_analytics.types.in_app_stream_name.InAppStreamName"
    ]
    """<p>Name prefix for in-application streams that Amazon Kinesis Analytics creates for the specific streaming source.</p>"""
    input_processing_configuration_update: NotRequired[
        "capo_kinesis_analytics.types.input_processing_configuration_update.InputProcessingConfigurationUpdate"
    ]
    """<p>Describes updates for an input processing configuration.</p>"""
    kinesis_streams_input_update: NotRequired[
        "capo_kinesis_analytics.types.kinesis_streams_input_update.KinesisStreamsInputUpdate"
    ]
    """<p>If an Amazon Kinesis stream is the streaming source to be updated, provides an updated stream Amazon Resource Name (ARN) and IAM role ARN.</p>"""
    kinesis_firehose_input_update: NotRequired[
        "capo_kinesis_analytics.types.kinesis_firehose_input_update.KinesisFirehoseInputUpdate"
    ]
    """<p>If an Amazon Kinesis Firehose delivery stream is the streaming source to be updated, provides an updated stream ARN and IAM role ARN.</p>"""
    input_schema_update: NotRequired[
        "capo_kinesis_analytics.types.input_schema_update.InputSchemaUpdate"
    ]
    """<p>Describes the data format on the streaming source, and how record elements on the streaming source map to columns of the in-application stream that is created.</p>"""
    input_parallelism_update: NotRequired[
        "capo_kinesis_analytics.types.input_parallelism_update.InputParallelismUpdate"
    ]
    """<p>Describes the parallelism updates (the number in-application streams Amazon Kinesis Analytics creates for the specific streaming source).</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InputUpdate) -> dict:
    out: dict = {}
    out["InputId"] = value["input_id"]
    if "name_prefix_update" in value:
        out["NamePrefixUpdate"] = value["name_prefix_update"]
    if "input_processing_configuration_update" in value:
        import capo_kinesis_analytics.types.input_processing_configuration_update

        out["InputProcessingConfigurationUpdate"] = (
            capo_kinesis_analytics.types.input_processing_configuration_update._serialize_aws_json_1_1(
                value["input_processing_configuration_update"]
            )
        )
    if "kinesis_streams_input_update" in value:
        import capo_kinesis_analytics.types.kinesis_streams_input_update

        out["KinesisStreamsInputUpdate"] = (
            capo_kinesis_analytics.types.kinesis_streams_input_update._serialize_aws_json_1_1(
                value["kinesis_streams_input_update"]
            )
        )
    if "kinesis_firehose_input_update" in value:
        import capo_kinesis_analytics.types.kinesis_firehose_input_update

        out["KinesisFirehoseInputUpdate"] = (
            capo_kinesis_analytics.types.kinesis_firehose_input_update._serialize_aws_json_1_1(
                value["kinesis_firehose_input_update"]
            )
        )
    if "input_schema_update" in value:
        import capo_kinesis_analytics.types.input_schema_update

        out["InputSchemaUpdate"] = (
            capo_kinesis_analytics.types.input_schema_update._serialize_aws_json_1_1(
                value["input_schema_update"]
            )
        )
    if "input_parallelism_update" in value:
        import capo_kinesis_analytics.types.input_parallelism_update

        out["InputParallelismUpdate"] = (
            capo_kinesis_analytics.types.input_parallelism_update._serialize_aws_json_1_1(
                value["input_parallelism_update"]
            )
        )
    return out
