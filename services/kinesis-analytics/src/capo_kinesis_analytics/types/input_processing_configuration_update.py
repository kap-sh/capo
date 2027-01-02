"""Generated from Smithy shape ``com.amazonaws.kinesisanalytics#InputProcessingConfigurationUpdate``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kinesis_analytics.types.input_lambda_processor_update


class InputProcessingConfigurationUpdate(TypedDict, closed=True):
    input_lambda_processor_update: "capo_kinesis_analytics.types.input_lambda_processor_update.InputLambdaProcessorUpdate"
    """<p>Provides update information for an <a href="https://docs.aws.amazon.com/kinesisanalytics/latest/dev/API_InputLambdaProcessor.html">InputLambdaProcessor</a>.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InputProcessingConfigurationUpdate) -> dict:
    out: dict = {}
    import capo_kinesis_analytics.types.input_lambda_processor_update

    out["InputLambdaProcessorUpdate"] = (
        capo_kinesis_analytics.types.input_lambda_processor_update._serialize_aws_json_1_1(
            value["input_lambda_processor_update"]
        )
    )
    return out
