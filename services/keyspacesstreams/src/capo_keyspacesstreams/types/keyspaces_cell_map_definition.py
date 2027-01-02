"""Generated from Smithy shape ``com.amazonaws.keyspacesstreams#KeyspacesCellMapDefinition``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_keyspacesstreams.types.keyspaces_cell_value
    import capo_keyspacesstreams.types.keyspaces_metadata


class KeyspacesCellMapDefinition(TypedDict, closed=True):
    key: NotRequired[
        "capo_keyspacesstreams.types.keyspaces_cell_value.KeyspacesCellValue"
    ]
    """<p>The key of this map entry in the Amazon Keyspaces cell.</p>"""
    value: NotRequired[
        "capo_keyspacesstreams.types.keyspaces_cell_value.KeyspacesCellValue"
    ]
    """<p>The value associated with the key in this map entry.</p>"""
    metadata: NotRequired[
        "capo_keyspacesstreams.types.keyspaces_metadata.KeyspacesMetadata"
    ]
    """<p>Metadata for this specific key-value pair within the map, such as timestamps and TTL information.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> KeyspacesCellMapDefinition:
    out: KeyspacesCellMapDefinition = {}  # type: ignore[typeddict-item]
    if data.get("key") is not None:
        import capo_keyspacesstreams.types.keyspaces_cell_value

        out["key"] = (
            capo_keyspacesstreams.types.keyspaces_cell_value._deserialize_aws_json_1_0(
                data["key"]
            )
        )
    if data.get("value") is not None:
        import capo_keyspacesstreams.types.keyspaces_cell_value

        out["value"] = (
            capo_keyspacesstreams.types.keyspaces_cell_value._deserialize_aws_json_1_0(
                data["value"]
            )
        )
    if data.get("metadata") is not None:
        import capo_keyspacesstreams.types.keyspaces_metadata

        out["metadata"] = (
            capo_keyspacesstreams.types.keyspaces_metadata._deserialize_aws_json_1_0(
                data["metadata"]
            )
        )
    return out
