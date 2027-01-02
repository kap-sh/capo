"""Generated from Smithy shape ``com.amazonaws.kinesisanalytics#InputProcessingConfigurationDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kinesis_analytics.types.input_lambda_processor_description


class InputProcessingConfigurationDescription(TypedDict, closed=True):
    input_lambda_processor_description: NotRequired[
        "capo_kinesis_analytics.types.input_lambda_processor_description.InputLambdaProcessorDescription"
    ]
    """<p>Provides configuration information about the associated <a href="https://docs.aws.amazon.com/kinesisanalytics/latest/dev/API_InputLambdaProcessorDescription.html">InputLambdaProcessorDescription</a>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> InputProcessingConfigurationDescription:
    out: InputProcessingConfigurationDescription = {}  # type: ignore[typeddict-item]
    if data.get("InputLambdaProcessorDescription") is not None:
        import capo_kinesis_analytics.types.input_lambda_processor_description

        out["input_lambda_processor_description"] = (
            capo_kinesis_analytics.types.input_lambda_processor_description._deserialize_aws_json_1_1(
                data["InputLambdaProcessorDescription"]
            )
        )
    return out
