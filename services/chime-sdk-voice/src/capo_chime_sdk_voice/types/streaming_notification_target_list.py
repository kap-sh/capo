"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#StreamingNotificationTargetList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.streaming_notification_target

StreamingNotificationTargetList: TypeAlias = list[
    "capo_chime_sdk_voice.types.streaming_notification_target.StreamingNotificationTarget"
]


# --- restJson1 ser/de ---
def _serialize_json(value: StreamingNotificationTargetList) -> list:
    import capo_chime_sdk_voice.types.streaming_notification_target

    out: list = []
    for item in value:
        out.append(
            capo_chime_sdk_voice.types.streaming_notification_target._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> StreamingNotificationTargetList:
    import capo_chime_sdk_voice.types.streaming_notification_target

    out: StreamingNotificationTargetList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_chime_sdk_voice.types.streaming_notification_target._deserialize_json(
                item
            )
        )
    return out
