"""Generated from Smithy shape ``com.amazonaws.inspector#AssessmentRunNotificationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector.types.assessment_run_notification

AssessmentRunNotificationList: TypeAlias = list[
    "capo_inspector.types.assessment_run_notification.AssessmentRunNotification"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AssessmentRunNotificationList:
    import capo_inspector.types.assessment_run_notification

    out: AssessmentRunNotificationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_inspector.types.assessment_run_notification._deserialize_aws_json_1_1(
                item
            )
        )
    return out
