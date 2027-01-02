"""Generated from Smithy shape ``com.amazonaws.assurance#BatchGetControlErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.batch_get_control_error

BatchGetControlErrorList: TypeAlias = list[
    "capo_assurance.types.batch_get_control_error.BatchGetControlError"
]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> BatchGetControlErrorList:
    import capo_assurance.types.batch_get_control_error

    out: BatchGetControlErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_assurance.types.batch_get_control_error._deserialize_cbor(item))
    return out
