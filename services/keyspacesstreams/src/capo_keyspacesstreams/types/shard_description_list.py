"""Generated from Smithy shape ``com.amazonaws.keyspacesstreams#ShardDescriptionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_keyspacesstreams.types.shard

ShardDescriptionList: TypeAlias = list["capo_keyspacesstreams.types.shard.Shard"]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> ShardDescriptionList:
    import capo_keyspacesstreams.types.shard

    out: ShardDescriptionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_keyspacesstreams.types.shard._deserialize_aws_json_1_0(item))
    return out
