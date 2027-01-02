"""Generated from Smithy shape ``com.amazonaws.bedrock#MetadataAttributeSchemaList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock.types.metadata_attribute_schema

MetadataAttributeSchemaList: TypeAlias = list[
    "capo_bedrock.types.metadata_attribute_schema.MetadataAttributeSchema"
]


# --- restJson1 ser/de ---
def _serialize_json(value: MetadataAttributeSchemaList) -> list:
    import capo_bedrock.types.metadata_attribute_schema

    out: list = []
    for item in value:
        out.append(capo_bedrock.types.metadata_attribute_schema._serialize_json(item))
    return out


def _deserialize_json(data: list) -> MetadataAttributeSchemaList:
    import capo_bedrock.types.metadata_attribute_schema

    out: MetadataAttributeSchemaList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_bedrock.types.metadata_attribute_schema._deserialize_json(item))
    return out


def _redact_sensitive(value: MetadataAttributeSchemaList) -> list[Any]:
    return ["*** Sensitive Data Redacted ***"] * len(value)
