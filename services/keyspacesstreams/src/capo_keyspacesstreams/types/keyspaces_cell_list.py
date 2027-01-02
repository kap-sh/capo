"""Generated from Smithy shape ``com.amazonaws.keyspacesstreams#KeyspacesCellList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_keyspacesstreams.types.keyspaces_cell

KeyspacesCellList: TypeAlias = list[
    "capo_keyspacesstreams.types.keyspaces_cell.KeyspacesCell"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> KeyspacesCellList:
    import capo_keyspacesstreams.types.keyspaces_cell

    out: KeyspacesCellList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_keyspacesstreams.types.keyspaces_cell._deserialize_aws_json_1_0(item)
        )
    return out
