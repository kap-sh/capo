"""Generated from Smithy shape ``com.amazonaws.kinesisanalytics#DiscoverInputSchemaRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_analytics.types.input_processing_configuration
    import capo_kinesis_analytics.types.input_starting_position_configuration
    import capo_kinesis_analytics.types.resource_arn
    import capo_kinesis_analytics.types.role_arn
    import capo_kinesis_analytics.types.s3_configuration


class DiscoverInputSchemaRequest(TypedDict, closed=True):
    resource_arn: NotRequired["capo_kinesis_analytics.types.resource_arn.ResourceARN"]
    """<p>Amazon Resource Name (ARN) of the streaming source.</p>"""
    role_arn: NotRequired["capo_kinesis_analytics.types.role_arn.RoleARN"]
    """<p>ARN of the IAM role that Amazon Kinesis Analytics can assume to access the stream on your behalf.</p>"""
    input_starting_position_configuration: NotRequired[
        "capo_kinesis_analytics.types.input_starting_position_configuration.InputStartingPositionConfiguration"
    ]
    """<p>Point at which you want Amazon Kinesis Analytics to start reading records from the specified streaming source discovery purposes.</p>"""
    s3_configuration: NotRequired[
        "capo_kinesis_analytics.types.s3_configuration.S3Configuration"
    ]
    """<p>Specify this parameter to discover a schema from data in an Amazon S3 object.</p>"""
    input_processing_configuration: NotRequired[
        "capo_kinesis_analytics.types.input_processing_configuration.InputProcessingConfiguration"
    ]
    """<p>The <a href="https://docs.aws.amazon.com/kinesisanalytics/latest/dev/API_InputProcessingConfiguration.html">InputProcessingConfiguration</a> to use to preprocess the records before discovering the schema of the records.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DiscoverInputSchemaRequest) -> dict:
    out: dict = {}
    if "resource_arn" in value:
        out["ResourceARN"] = value["resource_arn"]
    if "role_arn" in value:
        out["RoleARN"] = value["role_arn"]
    if "input_starting_position_configuration" in value:
        import capo_kinesis_analytics.types.input_starting_position_configuration

        out["InputStartingPositionConfiguration"] = (
            capo_kinesis_analytics.types.input_starting_position_configuration._serialize_aws_json_1_1(
                value["input_starting_position_configuration"]
            )
        )
    if "s3_configuration" in value:
        import capo_kinesis_analytics.types.s3_configuration

        out["S3Configuration"] = (
            capo_kinesis_analytics.types.s3_configuration._serialize_aws_json_1_1(
                value["s3_configuration"]
            )
        )
    if "input_processing_configuration" in value:
        import capo_kinesis_analytics.types.input_processing_configuration

        out["InputProcessingConfiguration"] = (
            capo_kinesis_analytics.types.input_processing_configuration._serialize_aws_json_1_1(
                value["input_processing_configuration"]
            )
        )
    return out
