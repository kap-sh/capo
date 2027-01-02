"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#AddApplicationInputProcessingConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.application_version_id
    import capo_kinesis_analytics_v2.types.id
    import capo_kinesis_analytics_v2.types.input_processing_configuration_description
    import capo_kinesis_analytics_v2.types.resource_arn


class AddApplicationInputProcessingConfigurationResponse(TypedDict, closed=True):
    application_arn: NotRequired[
        "capo_kinesis_analytics_v2.types.resource_arn.ResourceARN"
    ]
    """<p>The Amazon Resource Name (ARN) of the application.</p>"""
    application_version_id: NotRequired[
        "capo_kinesis_analytics_v2.types.application_version_id.ApplicationVersionId"
    ]
    """<p>Provides the current application version. </p>"""
    input_id: NotRequired["capo_kinesis_analytics_v2.types.id.Id"]
    """<p>The input ID that is associated with the application input. This is the ID that Kinesis Data Analytics assigns to each input configuration that you add to your application.</p>"""
    input_processing_configuration_description: NotRequired[
        "capo_kinesis_analytics_v2.types.input_processing_configuration_description.InputProcessingConfigurationDescription"
    ]
    """<p>The description of the preprocessor that executes on records in this input before the application's code is run.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> AddApplicationInputProcessingConfigurationResponse:
    out: AddApplicationInputProcessingConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("ApplicationARN") is not None:
        out["application_arn"] = data["ApplicationARN"]
    if data.get("ApplicationVersionId") is not None:
        out["application_version_id"] = data["ApplicationVersionId"]
    if data.get("InputId") is not None:
        out["input_id"] = data["InputId"]
    if data.get("InputProcessingConfigurationDescription") is not None:
        import capo_kinesis_analytics_v2.types.input_processing_configuration_description

        out["input_processing_configuration_description"] = (
            capo_kinesis_analytics_v2.types.input_processing_configuration_description._deserialize_aws_json_1_1(
                data["InputProcessingConfigurationDescription"]
            )
        )
    return out
