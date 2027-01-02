"""Generated from Smithy shape ``com.amazonaws.kinesisanalytics#AddApplicationInputProcessingConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kinesis_analytics.types.application_name
    import capo_kinesis_analytics.types.application_version_id
    import capo_kinesis_analytics.types.id
    import capo_kinesis_analytics.types.input_processing_configuration


class AddApplicationInputProcessingConfigurationRequest(TypedDict, closed=True):
    application_name: "capo_kinesis_analytics.types.application_name.ApplicationName"
    """<p>Name of the application to which you want to add the input processing configuration.</p>"""
    current_application_version_id: (
        "capo_kinesis_analytics.types.application_version_id.ApplicationVersionId"
    )
    """<p>Version of the application to which you want to add the input processing configuration. You can use the <a href="https://docs.aws.amazon.com/kinesisanalytics/latest/dev/API_DescribeApplication.html">DescribeApplication</a> operation to get the current application version. If the version specified is not the current version, the <code>ConcurrentModificationException</code> is returned.</p>"""
    input_id: "capo_kinesis_analytics.types.id.Id"
    """<p>The ID of the input configuration to add the input processing configuration to. You can get a list of the input IDs for an application using the <a href="https://docs.aws.amazon.com/kinesisanalytics/latest/dev/API_DescribeApplication.html">DescribeApplication</a> operation.</p>"""
    input_processing_configuration: "capo_kinesis_analytics.types.input_processing_configuration.InputProcessingConfiguration"
    """<p>The <a href="https://docs.aws.amazon.com/kinesisanalytics/latest/dev/API_InputProcessingConfiguration.html">InputProcessingConfiguration</a> to add to the application.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(
    value: AddApplicationInputProcessingConfigurationRequest,
) -> dict:
    out: dict = {}
    out["ApplicationName"] = value["application_name"]
    out["CurrentApplicationVersionId"] = value["current_application_version_id"]
    out["InputId"] = value["input_id"]
    import capo_kinesis_analytics.types.input_processing_configuration

    out["InputProcessingConfiguration"] = (
        capo_kinesis_analytics.types.input_processing_configuration._serialize_aws_json_1_1(
            value["input_processing_configuration"]
        )
    )
    return out
