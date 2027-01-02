"""Generated from Smithy shape ``com.amazonaws.qconnect#ToolOutputFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qconnect.types.tool_output_filter

ToolOutputFilterList: TypeAlias = list[
    "capo_qconnect.types.tool_output_filter.ToolOutputFilter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ToolOutputFilterList) -> list:
    import capo_qconnect.types.tool_output_filter

    out: list = []
    for item in value:
        out.append(capo_qconnect.types.tool_output_filter._serialize_json(item))
    return out


def _deserialize_json(data: list) -> ToolOutputFilterList:
    import capo_qconnect.types.tool_output_filter

    out: ToolOutputFilterList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_qconnect.types.tool_output_filter._deserialize_json(item))
    return out
