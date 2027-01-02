"""Generated from Smithy shape ``com.amazonaws.docdbelastic#ShardList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_docdb_elastic.types.shard

ShardList: TypeAlias = list["capo_docdb_elastic.types.shard.Shard"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ShardList:
    import capo_docdb_elastic.types.shard

    out: ShardList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_docdb_elastic.types.shard._deserialize_json(item))
    return out
