"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#MediaUrlList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.media_url_value

MediaUrlList: TypeAlias = list[
    "capo_pinpoint_sms_voice_v2.types.media_url_value.MediaUrlValue"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: MediaUrlList) -> list:
    return list(value)
