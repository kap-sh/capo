"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#SpecificToolChoice``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_runtime.types.tool_name


class SpecificToolChoice(TypedDict, closed=True):
    name: "capo_bedrock_runtime.types.tool_name.ToolName"
    """<p>The name of the tool that the model must request. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SpecificToolChoice) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    return out
