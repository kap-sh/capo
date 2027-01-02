"""Generated from Smithy shape ``com.amazonaws.qconnect#ToolOverrideInputValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qconnect.types.tool_override_input_value

ToolOverrideInputValueList: TypeAlias = list[
    "capo_qconnect.types.tool_override_input_value.ToolOverrideInputValue"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ToolOverrideInputValueList) -> list:
    import capo_qconnect.types.tool_override_input_value

    out: list = []
    for item in value:
        out.append(capo_qconnect.types.tool_override_input_value._serialize_json(item))
    return out


def _deserialize_json(data: list) -> ToolOverrideInputValueList:
    import capo_qconnect.types.tool_override_input_value

    out: ToolOverrideInputValueList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_qconnect.types.tool_override_input_value._deserialize_json(item)
        )
    return out
