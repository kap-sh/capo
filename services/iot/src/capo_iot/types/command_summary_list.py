"""Generated from Smithy shape ``com.amazonaws.iot#CommandSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.command_summary

CommandSummaryList: TypeAlias = list["capo_iot.types.command_summary.CommandSummary"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CommandSummaryList:
    import capo_iot.types.command_summary

    out: CommandSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot.types.command_summary._deserialize_json(item))
    return out
