"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#ToolSpecification``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_runtime.types.non_empty_string
    import capo_bedrock_runtime.types.tool_input_schema
    import capo_bedrock_runtime.types.tool_name


class ToolSpecification(TypedDict, closed=True):
    name: "capo_bedrock_runtime.types.tool_name.ToolName"
    """<p>The name for the tool.</p>"""
    description: NotRequired[
        "capo_bedrock_runtime.types.non_empty_string.NonEmptyString"
    ]
    """<p>The description for the tool.</p>"""
    input_schema: "capo_bedrock_runtime.types.tool_input_schema.ToolInputSchema"
    """<p>The input schema for the tool in JSON format.</p>"""
    strict: NotRequired["bool"]
    """<p>Flag to enable structured output enforcement on a tool usage response.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ToolSpecification) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    if "description" in value:
        out["description"] = value["description"]
    import capo_bedrock_runtime.types.tool_input_schema

    out["inputSchema"] = capo_bedrock_runtime.types.tool_input_schema._serialize_json(
        value["input_schema"]
    )
    if "strict" in value:
        out["strict"] = value["strict"]
    return out
