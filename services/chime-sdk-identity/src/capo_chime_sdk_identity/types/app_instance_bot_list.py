"""Generated from Smithy shape ``com.amazonaws.chimesdkidentity#AppInstanceBotList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_chime_sdk_identity.types.app_instance_bot_summary

AppInstanceBotList: TypeAlias = list[
    "capo_chime_sdk_identity.types.app_instance_bot_summary.AppInstanceBotSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AppInstanceBotList:
    import capo_chime_sdk_identity.types.app_instance_bot_summary

    out: AppInstanceBotList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_chime_sdk_identity.types.app_instance_bot_summary._deserialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: AppInstanceBotList) -> list[Any]:
    import capo_chime_sdk_identity.types.app_instance_bot_summary

    return [
        capo_chime_sdk_identity.types.app_instance_bot_summary._redact_sensitive(item)
        for item in value
    ]
