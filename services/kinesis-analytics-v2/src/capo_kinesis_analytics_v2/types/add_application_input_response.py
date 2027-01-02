"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#AddApplicationInputResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.application_version_id
    import capo_kinesis_analytics_v2.types.input_descriptions
    import capo_kinesis_analytics_v2.types.resource_arn


class AddApplicationInputResponse(TypedDict, closed=True):
    application_arn: NotRequired[
        "capo_kinesis_analytics_v2.types.resource_arn.ResourceARN"
    ]
    """<p>The Amazon Resource Name (ARN) of the application.</p>"""
    application_version_id: NotRequired[
        "capo_kinesis_analytics_v2.types.application_version_id.ApplicationVersionId"
    ]
    """<p>Provides the current application version.</p>"""
    input_descriptions: NotRequired[
        "capo_kinesis_analytics_v2.types.input_descriptions.InputDescriptions"
    ]
    """<p>Describes the application input configuration. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AddApplicationInputResponse:
    out: AddApplicationInputResponse = {}  # type: ignore[typeddict-item]
    if data.get("ApplicationARN") is not None:
        out["application_arn"] = data["ApplicationARN"]
    if data.get("ApplicationVersionId") is not None:
        out["application_version_id"] = data["ApplicationVersionId"]
    if data.get("InputDescriptions") is not None:
        import capo_kinesis_analytics_v2.types.input_descriptions

        out["input_descriptions"] = (
            capo_kinesis_analytics_v2.types.input_descriptions._deserialize_aws_json_1_1(
                data["InputDescriptions"]
            )
        )
    return out
