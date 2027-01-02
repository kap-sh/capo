"""Generated from Smithy shape ``com.amazonaws.comprehend#ListOfBlockReferences``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_comprehend.types.block_reference

ListOfBlockReferences: TypeAlias = list[
    "capo_comprehend.types.block_reference.BlockReference"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ListOfBlockReferences:
    import capo_comprehend.types.block_reference

    out: ListOfBlockReferences = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_comprehend.types.block_reference._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ListOfBlockReferences:
    import capo_comprehend.types.block_reference

    out: ListOfBlockReferences = []
    for item in data:
        if item is None:
            continue
        out.append(capo_comprehend.types.block_reference._deserialize_cbor(item))
    return out
