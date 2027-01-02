"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#InputProcessingConfigurationUpdate``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.input_lambda_processor_update


class InputProcessingConfigurationUpdate(TypedDict, closed=True):
    input_lambda_processor_update: "capo_kinesis_analytics_v2.types.input_lambda_processor_update.InputLambdaProcessorUpdate"
    """<p>Provides update information for an <a>InputLambdaProcessor</a>.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InputProcessingConfigurationUpdate) -> dict:
    out: dict = {}
    import capo_kinesis_analytics_v2.types.input_lambda_processor_update

    out["InputLambdaProcessorUpdate"] = (
        capo_kinesis_analytics_v2.types.input_lambda_processor_update._serialize_aws_json_1_1(
            value["input_lambda_processor_update"]
        )
    )
    return out
