"""Generated from Smithy shape ``com.amazonaws.keyspacesstreams#KeyspacesCellMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_keyspacesstreams.types.keyspaces_cell_map_definition

KeyspacesCellMap: TypeAlias = list[
    "capo_keyspacesstreams.types.keyspaces_cell_map_definition.KeyspacesCellMapDefinition"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> KeyspacesCellMap:
    import capo_keyspacesstreams.types.keyspaces_cell_map_definition

    out: KeyspacesCellMap = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_keyspacesstreams.types.keyspaces_cell_map_definition._deserialize_aws_json_1_0(
                item
            )
        )
    return out
