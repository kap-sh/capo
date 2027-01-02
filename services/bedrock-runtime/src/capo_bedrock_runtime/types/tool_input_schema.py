"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#ToolInputSchema``."""

from typing import TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_runtime.errors import SerializationError
from capo_bedrock_runtime.types._unknown import UnknownUnionMember


class ToolInputSchemaJsonMember(TypedDict, closed=True):
    json: "object"


ToolInputSchema: TypeAlias = ToolInputSchemaJsonMember | UnknownUnionMember


# --- restJson1 ser/de ---
def _serialize_json(value: ToolInputSchema) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ToolInputSchema: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "json" in value:
        return {"json": value["json"]}
    else:
        raise SerializationError("ToolInputSchema: no variant present")
