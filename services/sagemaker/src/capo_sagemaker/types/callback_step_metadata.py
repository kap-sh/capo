"""Generated from Smithy shape ``com.amazonaws.sagemaker#CallbackStepMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.callback_token
    import capo_sagemaker.types.output_parameter_list
    import capo_sagemaker.types.string256


class CallbackStepMetadata(TypedDict, closed=True):
    callback_token: NotRequired["capo_sagemaker.types.callback_token.CallbackToken"]
    """<p>The pipeline generated token from the Amazon SQS queue.</p>"""
    sqs_queue_url: NotRequired["capo_sagemaker.types.string256.String256"]
    """<p>The URL of the Amazon Simple Queue Service (Amazon SQS) queue used by the callback step.</p>"""
    output_parameters: NotRequired[
        "capo_sagemaker.types.output_parameter_list.OutputParameterList"
    ]
    """<p>A list of the output parameters of the callback step.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CallbackStepMetadata:
    out: CallbackStepMetadata = {}  # type: ignore[typeddict-item]
    if data.get("CallbackToken") is not None:
        out["callback_token"] = data["CallbackToken"]
    if data.get("SqsQueueUrl") is not None:
        out["sqs_queue_url"] = data["SqsQueueUrl"]
    if data.get("OutputParameters") is not None:
        import capo_sagemaker.types.output_parameter_list

        out["output_parameters"] = (
            capo_sagemaker.types.output_parameter_list._deserialize_aws_json_1_1(
                data["OutputParameters"]
            )
        )
    return out
