"""Generated from Smithy shape ``com.amazonaws.health#serviceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_health.types.service

serviceList: TypeAlias = list["capo_health.types.service.service"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: serviceList) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: serviceList) -> list:
    return list(value)
