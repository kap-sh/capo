"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#NotifyConfigurationFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.notify_configuration_filter

NotifyConfigurationFilterList: TypeAlias = list[
    "capo_pinpoint_sms_voice_v2.types.notify_configuration_filter.NotifyConfigurationFilter"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: NotifyConfigurationFilterList) -> list:
    import capo_pinpoint_sms_voice_v2.types.notify_configuration_filter

    out: list = []
    for item in value:
        out.append(
            capo_pinpoint_sms_voice_v2.types.notify_configuration_filter._serialize_aws_json_1_0(
                item
            )
        )
    return out
