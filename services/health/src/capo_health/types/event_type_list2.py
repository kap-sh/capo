"""Generated from Smithy shape ``com.amazonaws.health#eventTypeList2``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_health.types.event_type2

eventTypeList2: TypeAlias = list["capo_health.types.event_type2.EventType2"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: eventTypeList2) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: eventTypeList2) -> list:
    return list(value)
