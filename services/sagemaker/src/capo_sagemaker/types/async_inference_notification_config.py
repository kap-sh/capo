"""Generated from Smithy shape ``com.amazonaws.sagemaker#AsyncInferenceNotificationConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.async_notification_topic_type_list
    import capo_sagemaker.types.sns_topic_arn


class AsyncInferenceNotificationConfig(TypedDict, closed=True):
    success_topic: NotRequired["capo_sagemaker.types.sns_topic_arn.SnsTopicArn"]
    """<p>Amazon SNS topic to post a notification to when inference completes successfully. If no topic is provided, no notification is sent on success.</p>"""
    error_topic: NotRequired["capo_sagemaker.types.sns_topic_arn.SnsTopicArn"]
    """<p>Amazon SNS topic to post a notification to when inference fails. If no topic is provided, no notification is sent on failure.</p>"""
    include_inference_response_in: NotRequired[
        "capo_sagemaker.types.async_notification_topic_type_list.AsyncNotificationTopicTypeList"
    ]
    """<p>The Amazon SNS topics where you want the inference response to be included.</p> <note> <p>The inference response is included only if the response size is less than or equal to 128 KB.</p> </note>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AsyncInferenceNotificationConfig) -> dict:
    out: dict = {}
    if "success_topic" in value:
        out["SuccessTopic"] = value["success_topic"]
    if "error_topic" in value:
        out["ErrorTopic"] = value["error_topic"]
    if "include_inference_response_in" in value:
        import capo_sagemaker.types.async_notification_topic_type_list

        out["IncludeInferenceResponseIn"] = (
            capo_sagemaker.types.async_notification_topic_type_list._serialize_aws_json_1_1(
                value["include_inference_response_in"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> AsyncInferenceNotificationConfig:
    out: AsyncInferenceNotificationConfig = {}  # type: ignore[typeddict-item]
    if data.get("SuccessTopic") is not None:
        out["success_topic"] = data["SuccessTopic"]
    if data.get("ErrorTopic") is not None:
        out["error_topic"] = data["ErrorTopic"]
    if data.get("IncludeInferenceResponseIn") is not None:
        import capo_sagemaker.types.async_notification_topic_type_list

        out["include_inference_response_in"] = (
            capo_sagemaker.types.async_notification_topic_type_list._deserialize_aws_json_1_1(
                data["IncludeInferenceResponseIn"]
            )
        )
    return out
