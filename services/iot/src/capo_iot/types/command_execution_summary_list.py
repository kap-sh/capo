"""Generated from Smithy shape ``com.amazonaws.iot#CommandExecutionSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.command_execution_summary

CommandExecutionSummaryList: TypeAlias = list[
    "capo_iot.types.command_execution_summary.CommandExecutionSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CommandExecutionSummaryList:
    import capo_iot.types.command_execution_summary

    out: CommandExecutionSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot.types.command_execution_summary._deserialize_json(item))
    return out
