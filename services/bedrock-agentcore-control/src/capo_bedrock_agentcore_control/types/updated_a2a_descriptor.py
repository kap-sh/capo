"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#UpdatedA2aDescriptor``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.a2a_descriptor


class UpdatedA2aDescriptor(TypedDict, closed=True):
    optional_value: NotRequired[
        "capo_bedrock_agentcore_control.types.a2a_descriptor.A2aDescriptor"
    ]
    """<p>The updated A2A descriptor value.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdatedA2aDescriptor) -> dict:
    out: dict = {}
    if "optional_value" in value:
        import capo_bedrock_agentcore_control.types.a2a_descriptor

        out["optionalValue"] = (
            capo_bedrock_agentcore_control.types.a2a_descriptor._serialize_json(
                value["optional_value"]
            )
        )
    return out
