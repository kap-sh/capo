"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#UpdatedCustomDescriptor``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.custom_descriptor


class UpdatedCustomDescriptor(TypedDict, closed=True):
    optional_value: NotRequired[
        "capo_bedrock_agentcore_control.types.custom_descriptor.CustomDescriptor"
    ]
    """<p>The updated custom descriptor value.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdatedCustomDescriptor) -> dict:
    out: dict = {}
    if "optional_value" in value:
        import capo_bedrock_agentcore_control.types.custom_descriptor

        out["optionalValue"] = (
            capo_bedrock_agentcore_control.types.custom_descriptor._serialize_json(
                value["optional_value"]
            )
        )
    return out
