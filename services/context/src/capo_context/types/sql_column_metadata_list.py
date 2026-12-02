"""Generated from Smithy shape ``com.amazonaws.context#SqlColumnMetadataList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_context.types.sql_column_metadata

SqlColumnMetadataList: TypeAlias = list[
    "capo_context.types.sql_column_metadata.SqlColumnMetadata"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: SqlColumnMetadataList) -> list:
    import capo_context.types.sql_column_metadata

    out: list = []
    for item in value:
        out.append(capo_context.types.sql_column_metadata.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> SqlColumnMetadataList:
    import capo_context.types.sql_column_metadata

    out: SqlColumnMetadataList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_context.types.sql_column_metadata.deserialize_cbor(item))
    return out


def redact_sensitive(value: SqlColumnMetadataList) -> list[Any]:
    import capo_context.types.sql_column_metadata

    return [
        capo_context.types.sql_column_metadata.redact_sensitive(item) for item in value
    ]
