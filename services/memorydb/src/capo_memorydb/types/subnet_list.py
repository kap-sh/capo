"""Generated from Smithy shape ``com.amazonaws.memorydb#SubnetList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_memorydb.types.subnet

SubnetList: TypeAlias = list["capo_memorydb.types.subnet.Subnet"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SubnetList:
    import capo_memorydb.types.subnet

    out: SubnetList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_memorydb.types.subnet._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> SubnetList:
    import capo_memorydb.types.subnet

    out: SubnetList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_memorydb.types.subnet._deserialize_cbor(item))
    return out
