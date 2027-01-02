"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#CountryLaunchStatusInformationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.country_launch_status_information

CountryLaunchStatusInformationList: TypeAlias = list[
    "capo_pinpoint_sms_voice_v2.types.country_launch_status_information.CountryLaunchStatusInformation"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> CountryLaunchStatusInformationList:
    import capo_pinpoint_sms_voice_v2.types.country_launch_status_information

    out: CountryLaunchStatusInformationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_pinpoint_sms_voice_v2.types.country_launch_status_information._deserialize_aws_json_1_0(
                item
            )
        )
    return out
