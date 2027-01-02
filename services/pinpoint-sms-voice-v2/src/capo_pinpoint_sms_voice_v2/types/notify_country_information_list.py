"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#NotifyCountryInformationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.notify_country_information

NotifyCountryInformationList: TypeAlias = list[
    "capo_pinpoint_sms_voice_v2.types.notify_country_information.NotifyCountryInformation"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> NotifyCountryInformationList:
    import capo_pinpoint_sms_voice_v2.types.notify_country_information

    out: NotifyCountryInformationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_pinpoint_sms_voice_v2.types.notify_country_information._deserialize_aws_json_1_0(
                item
            )
        )
    return out
