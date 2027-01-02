"""Generated from Smithy shape ``com.amazonaws.s3tables#TableMetadata``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_s3tables.errors import SerializationError
from capo_s3tables.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_s3tables.types.iceberg_metadata


class TableMetadataIcebergMember(TypedDict, closed=True):
    iceberg: "capo_s3tables.types.iceberg_metadata.IcebergMetadata"


TableMetadata: TypeAlias = TableMetadataIcebergMember | UnknownUnionMember


# --- restJson1 ser/de ---
def _serialize_json(value: TableMetadata) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"TableMetadata: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "iceberg" in value:
        import capo_s3tables.types.iceberg_metadata

        return {
            "iceberg": capo_s3tables.types.iceberg_metadata._serialize_json(
                value["iceberg"]
            )
        }
    else:
        raise SerializationError("TableMetadata: no variant present")
