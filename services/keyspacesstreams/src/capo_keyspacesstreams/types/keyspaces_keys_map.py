"""Generated from Smithy shape ``com.amazonaws.keyspacesstreams#KeyspacesKeysMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_keyspacesstreams.types.keyspaces_cell_value

KeyspacesKeysMap: TypeAlias = dict[
    "str", "capo_keyspacesstreams.types.keyspaces_cell_value.KeyspacesCellValue"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> KeyspacesKeysMap:
    out: KeyspacesKeysMap = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_keyspacesstreams.types.keyspaces_cell_value

        out[key] = (
            capo_keyspacesstreams.types.keyspaces_cell_value._deserialize_aws_json_1_0(
                value
            )
        )
    return out
