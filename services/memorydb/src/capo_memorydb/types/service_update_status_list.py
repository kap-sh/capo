"""Generated from Smithy shape ``com.amazonaws.memorydb#ServiceUpdateStatusList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_memorydb.types.service_update_status

ServiceUpdateStatusList: TypeAlias = list[
    "capo_memorydb.types.service_update_status.ServiceUpdateStatus"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ServiceUpdateStatusList) -> list:
    import capo_memorydb.types.service_update_status

    out: list = []
    for item in value:
        out.append(
            capo_memorydb.types.service_update_status._serialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ServiceUpdateStatusList) -> list:
    import capo_memorydb.types.service_update_status

    out: list = []
    for item in value:
        out.append(capo_memorydb.types.service_update_status._serialize_cbor(item))
    return out
