"""Generated from Smithy shape ``com.amazonaws.memorydb#ServiceUpdateList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_memorydb.types.service_update

ServiceUpdateList: TypeAlias = list["capo_memorydb.types.service_update.ServiceUpdate"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ServiceUpdateList:
    import capo_memorydb.types.service_update

    out: ServiceUpdateList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_memorydb.types.service_update._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ServiceUpdateList:
    import capo_memorydb.types.service_update

    out: ServiceUpdateList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_memorydb.types.service_update._deserialize_cbor(item))
    return out
