"""Generated from Smithy shape ``com.amazonaws.memorydb#SubnetGroupList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_memorydb.types.subnet_group

SubnetGroupList: TypeAlias = list["capo_memorydb.types.subnet_group.SubnetGroup"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SubnetGroupList:
    import capo_memorydb.types.subnet_group

    out: SubnetGroupList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_memorydb.types.subnet_group._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> SubnetGroupList:
    import capo_memorydb.types.subnet_group

    out: SubnetGroupList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_memorydb.types.subnet_group._deserialize_cbor(item))
    return out
