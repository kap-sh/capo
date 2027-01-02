"""Generated from Smithy shape ``com.amazonaws.sagemaker#AsyncNotificationTopicTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.async_notification_topic_types

AsyncNotificationTopicTypeList: TypeAlias = list[
    "capo_sagemaker.types.async_notification_topic_types.AsyncNotificationTopicTypes"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AsyncNotificationTopicTypeList) -> list:
    import capo_sagemaker.types.async_notification_topic_types

    out: list = []
    for item in value:
        out.append(
            capo_sagemaker.types.async_notification_topic_types._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> AsyncNotificationTopicTypeList:
    import capo_sagemaker.types.async_notification_topic_types

    out: AsyncNotificationTopicTypeList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.async_notification_topic_types._deserialize_aws_json_1_1(
                item
            )
        )
    return out
