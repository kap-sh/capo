"""Generated from Smithy shape ``com.amazonaws.connect#EvaluationReviewNotificationRecipientList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.evaluation_review_notification_recipient

EvaluationReviewNotificationRecipientList: TypeAlias = list[
    "capo_connect.types.evaluation_review_notification_recipient.EvaluationReviewNotificationRecipient"
]


# --- restJson1 ser/de ---
def _serialize_json(value: EvaluationReviewNotificationRecipientList) -> list:
    import capo_connect.types.evaluation_review_notification_recipient

    out: list = []
    for item in value:
        out.append(
            capo_connect.types.evaluation_review_notification_recipient._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> EvaluationReviewNotificationRecipientList:
    import capo_connect.types.evaluation_review_notification_recipient

    out: EvaluationReviewNotificationRecipientList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_connect.types.evaluation_review_notification_recipient._deserialize_json(
                item
            )
        )
    return out
