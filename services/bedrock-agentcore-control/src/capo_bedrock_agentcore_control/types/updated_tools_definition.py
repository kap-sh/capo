"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#UpdatedToolsDefinition``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.tools_definition


class UpdatedToolsDefinition(TypedDict, closed=True):
    optional_value: NotRequired[
        "capo_bedrock_agentcore_control.types.tools_definition.ToolsDefinition"
    ]
    """<p>The updated tools definition value.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdatedToolsDefinition) -> dict:
    out: dict = {}
    if "optional_value" in value:
        import capo_bedrock_agentcore_control.types.tools_definition

        out["optionalValue"] = (
            capo_bedrock_agentcore_control.types.tools_definition._serialize_json(
                value["optional_value"]
            )
        )
    return out
