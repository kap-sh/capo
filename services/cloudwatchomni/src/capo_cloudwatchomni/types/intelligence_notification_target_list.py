"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#IntelligenceNotificationTargetList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.intelligence_notification_target_entry

IntelligenceNotificationTargetList: TypeAlias = list[
    "capo_cloudwatchomni.types.intelligence_notification_target_entry.IntelligenceNotificationTargetEntry"
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: IntelligenceNotificationTargetList) -> list:
    import capo_cloudwatchomni.types.intelligence_notification_target_entry

    out: list = []
    for item in value:
        out.append(
            capo_cloudwatchomni.types.intelligence_notification_target_entry._serialize_cbor(
                item
            )
        )
    return out


def _deserialize_cbor(data: list) -> IntelligenceNotificationTargetList:
    import capo_cloudwatchomni.types.intelligence_notification_target_entry

    out: IntelligenceNotificationTargetList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudwatchomni.types.intelligence_notification_target_entry._deserialize_cbor(
                item
            )
        )
    return out
