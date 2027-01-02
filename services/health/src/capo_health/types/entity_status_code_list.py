"""Generated from Smithy shape ``com.amazonaws.health#entityStatusCodeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_health.types.entity_status_code

entityStatusCodeList: TypeAlias = list[
    "capo_health.types.entity_status_code.entityStatusCode"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: entityStatusCodeList) -> list:
    import capo_health.types.entity_status_code

    out: list = []
    for item in value:
        out.append(capo_health.types.entity_status_code._serialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: entityStatusCodeList) -> list:
    import capo_health.types.entity_status_code

    out: list = []
    for item in value:
        out.append(capo_health.types.entity_status_code._serialize_cbor(item))
    return out
