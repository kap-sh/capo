"""Generated from Smithy shape ``com.amazonaws.comprehend#BatchItemErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_comprehend.types.batch_item_error

BatchItemErrorList: TypeAlias = list[
    "capo_comprehend.types.batch_item_error.BatchItemError"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> BatchItemErrorList:
    import capo_comprehend.types.batch_item_error

    out: BatchItemErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_comprehend.types.batch_item_error._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> BatchItemErrorList:
    import capo_comprehend.types.batch_item_error

    out: BatchItemErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_comprehend.types.batch_item_error._deserialize_cbor(item))
    return out
