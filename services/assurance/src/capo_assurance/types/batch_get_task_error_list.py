"""Generated from Smithy shape ``com.amazonaws.assurance#BatchGetTaskErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.batch_get_task_error

BatchGetTaskErrorList: TypeAlias = list[
    "capo_assurance.types.batch_get_task_error.BatchGetTaskError"
]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> BatchGetTaskErrorList:
    import capo_assurance.types.batch_get_task_error

    out: BatchGetTaskErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_assurance.types.batch_get_task_error._deserialize_cbor(item))
    return out
