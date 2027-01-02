"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#NotifyConfigurationInformationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.notify_configuration_information

NotifyConfigurationInformationList: TypeAlias = list[
    "capo_pinpoint_sms_voice_v2.types.notify_configuration_information.NotifyConfigurationInformation"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> NotifyConfigurationInformationList:
    import capo_pinpoint_sms_voice_v2.types.notify_configuration_information

    out: NotifyConfigurationInformationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_pinpoint_sms_voice_v2.types.notify_configuration_information._deserialize_aws_json_1_0(
                item
            )
        )
    return out
