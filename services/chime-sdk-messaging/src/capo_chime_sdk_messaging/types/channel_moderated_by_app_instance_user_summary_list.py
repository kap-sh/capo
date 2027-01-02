"""Generated from Smithy shape ``com.amazonaws.chimesdkmessaging#ChannelModeratedByAppInstanceUserSummaryList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_chime_sdk_messaging.types.channel_moderated_by_app_instance_user_summary

ChannelModeratedByAppInstanceUserSummaryList: TypeAlias = list[
    "capo_chime_sdk_messaging.types.channel_moderated_by_app_instance_user_summary.ChannelModeratedByAppInstanceUserSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ChannelModeratedByAppInstanceUserSummaryList:
    import capo_chime_sdk_messaging.types.channel_moderated_by_app_instance_user_summary

    out: ChannelModeratedByAppInstanceUserSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_chime_sdk_messaging.types.channel_moderated_by_app_instance_user_summary._deserialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: ChannelModeratedByAppInstanceUserSummaryList) -> list[Any]:
    import capo_chime_sdk_messaging.types.channel_moderated_by_app_instance_user_summary

    return [
        capo_chime_sdk_messaging.types.channel_moderated_by_app_instance_user_summary._redact_sensitive(
            item
        )
        for item in value
    ]
