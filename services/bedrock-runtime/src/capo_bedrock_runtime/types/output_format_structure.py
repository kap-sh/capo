"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#OutputFormatStructure``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_runtime.errors import SerializationError
from capo_bedrock_runtime.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_runtime.types.json_schema_definition


class OutputFormatStructureJsonSchemaMember(TypedDict, closed=True):
    jsonSchema: "capo_bedrock_runtime.types.json_schema_definition.JsonSchemaDefinition"


OutputFormatStructure: TypeAlias = (
    OutputFormatStructureJsonSchemaMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: OutputFormatStructure) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"OutputFormatStructure: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "jsonSchema" in value:
        import capo_bedrock_runtime.types.json_schema_definition

        return {
            "jsonSchema": capo_bedrock_runtime.types.json_schema_definition._serialize_json(
                value["jsonSchema"]
            )
        }
    else:
        raise SerializationError("OutputFormatStructure: no variant present")
