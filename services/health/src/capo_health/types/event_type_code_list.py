"""Generated from Smithy shape ``com.amazonaws.health#EventTypeCodeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_health.types.event_type_code

EventTypeCodeList: TypeAlias = list["capo_health.types.event_type_code.eventTypeCode"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: EventTypeCodeList) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: EventTypeCodeList) -> list:
    return list(value)
