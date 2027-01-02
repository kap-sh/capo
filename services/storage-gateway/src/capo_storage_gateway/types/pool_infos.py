"""Generated from Smithy shape ``com.amazonaws.storagegateway#PoolInfos``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_storage_gateway.types.pool_info

PoolInfos: TypeAlias = list["capo_storage_gateway.types.pool_info.PoolInfo"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> PoolInfos:
    import capo_storage_gateway.types.pool_info

    out: PoolInfos = []
    for item in data:
        if item is None:
            continue
        out.append(capo_storage_gateway.types.pool_info._deserialize_aws_json_1_1(item))
    return out
