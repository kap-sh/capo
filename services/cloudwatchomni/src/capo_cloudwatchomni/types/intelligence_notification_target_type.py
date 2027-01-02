"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#IntelligenceNotificationTargetType``."""

from typing import Literal, TypeAlias, cast

"""The kind of destination an Intelligence notification target sends to."""
IntelligenceNotificationTargetType: TypeAlias = Literal[
    "sns",
    "slack",
    "pagerduty",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: IntelligenceNotificationTargetType) -> str:
    return value


def _deserialize_cbor(data: str) -> IntelligenceNotificationTargetType:
    return cast(IntelligenceNotificationTargetType, data)
