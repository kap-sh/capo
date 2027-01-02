"""Generated from Smithy shape ``com.amazonaws.s3tables#SchemaV2FieldList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_s3tables.types.schema_v2_field

SchemaV2FieldList: TypeAlias = list["capo_s3tables.types.schema_v2_field.SchemaV2Field"]


# --- restJson1 ser/de ---
def _serialize_json(value: SchemaV2FieldList) -> list:
    import capo_s3tables.types.schema_v2_field

    out: list = []
    for item in value:
        out.append(capo_s3tables.types.schema_v2_field._serialize_json(item))
    return out
