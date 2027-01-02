"""Generated from Smithy shape ``com.amazonaws.health#eventStatusCodeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_health.types.event_status_code

eventStatusCodeList: TypeAlias = list[
    "capo_health.types.event_status_code.eventStatusCode"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: eventStatusCodeList) -> list:
    import capo_health.types.event_status_code

    out: list = []
    for item in value:
        out.append(capo_health.types.event_status_code._serialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: eventStatusCodeList) -> list:
    import capo_health.types.event_status_code

    out: list = []
    for item in value:
        out.append(capo_health.types.event_status_code._serialize_cbor(item))
    return out
