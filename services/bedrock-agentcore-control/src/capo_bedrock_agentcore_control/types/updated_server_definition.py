"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#UpdatedServerDefinition``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.server_definition


class UpdatedServerDefinition(TypedDict, closed=True):
    optional_value: NotRequired[
        "capo_bedrock_agentcore_control.types.server_definition.ServerDefinition"
    ]
    """<p>The updated server definition value.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdatedServerDefinition) -> dict:
    out: dict = {}
    if "optional_value" in value:
        import capo_bedrock_agentcore_control.types.server_definition

        out["optionalValue"] = (
            capo_bedrock_agentcore_control.types.server_definition._serialize_json(
                value["optional_value"]
            )
        )
    return out
