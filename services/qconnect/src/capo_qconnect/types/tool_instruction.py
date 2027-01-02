"""Generated from Smithy shape ``com.amazonaws.qconnect#ToolInstruction``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qconnect.types.tool_example_list


class ToolInstruction(TypedDict, closed=True):
    instruction: NotRequired["str"]
    """<p>The instruction text for the tool.</p>"""
    examples: NotRequired["capo_qconnect.types.tool_example_list.ToolExampleList"]
    """<p>Examples for using the tool.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ToolInstruction) -> dict:
    out: dict = {}
    if "instruction" in value:
        out["instruction"] = value["instruction"]
    if "examples" in value:
        import capo_qconnect.types.tool_example_list

        out["examples"] = capo_qconnect.types.tool_example_list._serialize_json(
            value["examples"]
        )
    return out


def _deserialize_json(data: dict) -> ToolInstruction:
    out: ToolInstruction = {}  # type: ignore[typeddict-item]
    if data.get("instruction") is not None:
        out["instruction"] = data["instruction"]
    if data.get("examples") is not None:
        import capo_qconnect.types.tool_example_list

        out["examples"] = capo_qconnect.types.tool_example_list._deserialize_json(
            data["examples"]
        )
    return out
