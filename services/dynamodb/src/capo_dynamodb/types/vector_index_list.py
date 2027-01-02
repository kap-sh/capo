"""Generated from Smithy shape ``com.amazonaws.dynamodb#VectorIndexList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dynamodb.types.vector_index

VectorIndexList: TypeAlias = list["capo_dynamodb.types.vector_index.VectorIndex"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: VectorIndexList) -> list:
    import capo_dynamodb.types.vector_index

    out: list = []
    for item in value:
        out.append(capo_dynamodb.types.vector_index._serialize_aws_json_1_0(item))
    return out


def _deserialize_aws_json_1_0(data: list) -> VectorIndexList:
    import capo_dynamodb.types.vector_index

    out: VectorIndexList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_dynamodb.types.vector_index._deserialize_aws_json_1_0(item))
    return out
