"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#NotifyTemplateInformationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.notify_template_information

NotifyTemplateInformationList: TypeAlias = list[
    "capo_pinpoint_sms_voice_v2.types.notify_template_information.NotifyTemplateInformation"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> NotifyTemplateInformationList:
    import capo_pinpoint_sms_voice_v2.types.notify_template_information

    out: NotifyTemplateInformationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_pinpoint_sms_voice_v2.types.notify_template_information._deserialize_aws_json_1_0(
                item
            )
        )
    return out
