"""Generated from Smithy shape ``com.amazonaws.keyspacesstreams#KeyspacesRow``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_keyspacesstreams.types.keyspaces_cells
    import capo_keyspacesstreams.types.keyspaces_metadata


class KeyspacesRow(TypedDict, closed=True):
    value_cells: NotRequired[
        "capo_keyspacesstreams.types.keyspaces_cells.KeyspacesCells"
    ]
    """<p>A map of regular (non-static) column cells in the row, where keys are column names and values are the corresponding cells.</p>"""
    static_cells: NotRequired[
        "capo_keyspacesstreams.types.keyspaces_cells.KeyspacesCells"
    ]
    """<p>A map of static column cells shared by all rows with the same partition key, where keys are column names and values are the corresponding cells.</p>"""
    row_metadata: NotRequired[
        "capo_keyspacesstreams.types.keyspaces_metadata.KeyspacesMetadata"
    ]
    """<p>Metadata that applies to the entire row, such as timestamps and TTL information.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> KeyspacesRow:
    out: KeyspacesRow = {}  # type: ignore[typeddict-item]
    if data.get("valueCells") is not None:
        import capo_keyspacesstreams.types.keyspaces_cells

        out["value_cells"] = (
            capo_keyspacesstreams.types.keyspaces_cells._deserialize_aws_json_1_0(
                data["valueCells"]
            )
        )
    if data.get("staticCells") is not None:
        import capo_keyspacesstreams.types.keyspaces_cells

        out["static_cells"] = (
            capo_keyspacesstreams.types.keyspaces_cells._deserialize_aws_json_1_0(
                data["staticCells"]
            )
        )
    if data.get("rowMetadata") is not None:
        import capo_keyspacesstreams.types.keyspaces_metadata

        out["row_metadata"] = (
            capo_keyspacesstreams.types.keyspaces_metadata._deserialize_aws_json_1_0(
                data["rowMetadata"]
            )
        )
    return out
