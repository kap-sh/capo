"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#TagList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.tag

TagList: TypeAlias = list["capo_pinpoint_sms_voice_v2.types.tag.Tag"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: TagList) -> list:
    import capo_pinpoint_sms_voice_v2.types.tag

    out: list = []
    for item in value:
        out.append(capo_pinpoint_sms_voice_v2.types.tag._serialize_aws_json_1_0(item))
    return out


def _deserialize_aws_json_1_0(data: list) -> TagList:
    import capo_pinpoint_sms_voice_v2.types.tag

    out: TagList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_pinpoint_sms_voice_v2.types.tag._deserialize_aws_json_1_0(item))
    return out
