"""Generated from Smithy shape ``com.amazonaws.memorydb#PendingModifiedServiceUpdateList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_memorydb.types.pending_modified_service_update

PendingModifiedServiceUpdateList: TypeAlias = list[
    "capo_memorydb.types.pending_modified_service_update.PendingModifiedServiceUpdate"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> PendingModifiedServiceUpdateList:
    import capo_memorydb.types.pending_modified_service_update

    out: PendingModifiedServiceUpdateList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_memorydb.types.pending_modified_service_update._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> PendingModifiedServiceUpdateList:
    import capo_memorydb.types.pending_modified_service_update

    out: PendingModifiedServiceUpdateList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_memorydb.types.pending_modified_service_update._deserialize_cbor(item)
        )
    return out
