"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#IntelligenceNotificationServiceNameList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.intelligence_notification_service_name

IntelligenceNotificationServiceNameList: TypeAlias = list[
    "capo_cloudwatchomni.types.intelligence_notification_service_name.IntelligenceNotificationServiceName"
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: IntelligenceNotificationServiceNameList) -> list:
    return list(value)


def _deserialize_cbor(data: list) -> IntelligenceNotificationServiceNameList:
    return [item for item in data if item is not None]
