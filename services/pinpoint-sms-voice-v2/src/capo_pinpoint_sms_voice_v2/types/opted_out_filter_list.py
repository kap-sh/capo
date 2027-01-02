"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#OptedOutFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.opted_out_filter

OptedOutFilterList: TypeAlias = list[
    "capo_pinpoint_sms_voice_v2.types.opted_out_filter.OptedOutFilter"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: OptedOutFilterList) -> list:
    import capo_pinpoint_sms_voice_v2.types.opted_out_filter

    out: list = []
    for item in value:
        out.append(
            capo_pinpoint_sms_voice_v2.types.opted_out_filter._serialize_aws_json_1_0(
                item
            )
        )
    return out
