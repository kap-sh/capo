"""Generated from Smithy shape ``com.amazonaws.s3tables#SchemaV2FieldType``."""

from typing import Literal, TypeAlias

SchemaV2FieldType: TypeAlias = Literal["struct",]


# --- restJson1 ser/de ---
def _serialize_json(value: SchemaV2FieldType) -> str:
    return value
