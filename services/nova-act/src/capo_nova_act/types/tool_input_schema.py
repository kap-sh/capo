"""Generated from Smithy shape ``com.amazonaws.novaact#ToolInputSchema``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_nova_act.errors import SerializationError
from capo_nova_act.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_nova_act.types.tool_input_schema_document


class ToolInputSchemaJsonMember(TypedDict, closed=True):
    json: "capo_nova_act.types.tool_input_schema_document.ToolInputSchemaDocument"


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
