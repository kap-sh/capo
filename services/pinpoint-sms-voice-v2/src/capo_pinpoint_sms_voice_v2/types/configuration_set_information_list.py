"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#ConfigurationSetInformationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.configuration_set_information

ConfigurationSetInformationList: TypeAlias = list[
    "capo_pinpoint_sms_voice_v2.types.configuration_set_information.ConfigurationSetInformation"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ConfigurationSetInformationList:
    import capo_pinpoint_sms_voice_v2.types.configuration_set_information

    out: ConfigurationSetInformationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_pinpoint_sms_voice_v2.types.configuration_set_information._deserialize_aws_json_1_0(
                item
            )
        )
    return out
