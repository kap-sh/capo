"""Generated from Smithy shape ``com.amazonaws.assurance#BatchGetTaskErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.batch_get_task_error

BatchGetTaskErrorList: TypeAlias = list[
    "capo_assurance.types.batch_get_task_error.BatchGetTaskError"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: BatchGetTaskErrorList) -> list:
    import capo_assurance.types.batch_get_task_error

    out: list = []
    for item in value:
        out.append(capo_assurance.types.batch_get_task_error.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> BatchGetTaskErrorList:
    import capo_assurance.types.batch_get_task_error

    out: BatchGetTaskErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_assurance.types.batch_get_task_error.deserialize_cbor(item))
    return out
