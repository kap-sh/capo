"""Generated from Smithy shape ``com.amazonaws.migrationhuborchestrator#ToolsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_migrationhuborchestrator.types.tool

ToolsList: TypeAlias = list["capo_migrationhuborchestrator.types.tool.Tool"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ToolsList:
    import capo_migrationhuborchestrator.types.tool

    out: ToolsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_migrationhuborchestrator.types.tool._deserialize_json(item))
    return out
