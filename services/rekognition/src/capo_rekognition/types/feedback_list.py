"""Generated from Smithy shape ``com.amazonaws.rekognition#FeedbackList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rekognition.types.feedback_item

FeedbackList: TypeAlias = list["capo_rekognition.types.feedback_item.FeedbackItem"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> FeedbackList:
    import capo_rekognition.types.feedback_item

    out: FeedbackList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_rekognition.types.feedback_item._deserialize_aws_json_1_1(item))
    return out
