"""Generated from Smithy shape ``com.amazonaws.s3tables#SchemaFieldList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_s3tables.types.schema_field

SchemaFieldList: TypeAlias = list["capo_s3tables.types.schema_field.SchemaField"]


# --- restJson1 ser/de ---
def _serialize_json(value: SchemaFieldList) -> list:
    import capo_s3tables.types.schema_field

    out: list = []
    for item in value:
        out.append(capo_s3tables.types.schema_field._serialize_json(item))
    return out
