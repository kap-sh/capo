"""Generated from Smithy shape ``com.amazonaws.dynamodb#ReplicaList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dynamodb.types.replica

ReplicaList: TypeAlias = list["capo_dynamodb.types.replica.Replica"]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ReplicaList) -> list:
    import capo_dynamodb.types.replica

    out: list = []
    for item in value:
        out.append(capo_dynamodb.types.replica._serialize_aws_json_1_0(item))
    return out


def _deserialize_aws_json_1_0(data: list) -> ReplicaList:
    import capo_dynamodb.types.replica

    out: ReplicaList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_dynamodb.types.replica._deserialize_aws_json_1_0(item))
    return out
