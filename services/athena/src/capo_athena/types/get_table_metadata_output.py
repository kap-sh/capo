"""Generated from Smithy shape ``com.amazonaws.athena#GetTableMetadataOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_athena.types.table_metadata


class GetTableMetadataOutput(TypedDict, closed=True):
    table_metadata: NotRequired["capo_athena.types.table_metadata.TableMetadata"]
    """<p>An object that contains table metadata.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetTableMetadataOutput) -> dict:
    out: dict = {}
    if "table_metadata" in value:
        import capo_athena.types.table_metadata

        out["TableMetadata"] = capo_athena.types.table_metadata.serialize_json(
            value["table_metadata"]
        )
    return out


def deserialize_json(data: dict) -> GetTableMetadataOutput:
    out: GetTableMetadataOutput = {}  # type: ignore[typeddict-item]
    if data.get("TableMetadata") is not None:
        import capo_athena.types.table_metadata

        out["table_metadata"] = capo_athena.types.table_metadata.deserialize_json(
            data["TableMetadata"]
        )
    return out
