"""Generated from Smithy shape ``com.amazonaws.pi#ResponsePartitionKeyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pi.types.response_partition_key

ResponsePartitionKeyList: TypeAlias = list[
    "capo_pi.types.response_partition_key.ResponsePartitionKey"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ResponsePartitionKeyList:
    import capo_pi.types.response_partition_key

    out: ResponsePartitionKeyList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_pi.types.response_partition_key._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ResponsePartitionKeyList:
    import capo_pi.types.response_partition_key

    out: ResponsePartitionKeyList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_pi.types.response_partition_key._deserialize_cbor(item))
    return out
