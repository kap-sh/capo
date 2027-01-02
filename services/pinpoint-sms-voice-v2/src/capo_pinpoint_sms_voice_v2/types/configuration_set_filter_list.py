"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#ConfigurationSetFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.configuration_set_filter

ConfigurationSetFilterList: TypeAlias = list[
    "capo_pinpoint_sms_voice_v2.types.configuration_set_filter.ConfigurationSetFilter"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ConfigurationSetFilterList) -> list:
    import capo_pinpoint_sms_voice_v2.types.configuration_set_filter

    out: list = []
    for item in value:
        out.append(
            capo_pinpoint_sms_voice_v2.types.configuration_set_filter._serialize_aws_json_1_0(
                item
            )
        )
    return out
