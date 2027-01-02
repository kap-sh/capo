"""Generated from Smithy shape ``com.amazonaws.novaact#ToolSpecs``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_nova_act.types.tool_spec

ToolSpecs: TypeAlias = list["capo_nova_act.types.tool_spec.ToolSpec"]


# --- restJson1 ser/de ---
def _serialize_json(value: ToolSpecs) -> list:
    import capo_nova_act.types.tool_spec

    out: list = []
    for item in value:
        out.append(capo_nova_act.types.tool_spec._serialize_json(item))
    return out


def _redact_sensitive(value: ToolSpecs) -> list[Any]:
    import capo_nova_act.types.tool_spec

    return [capo_nova_act.types.tool_spec._redact_sensitive(item) for item in value]
