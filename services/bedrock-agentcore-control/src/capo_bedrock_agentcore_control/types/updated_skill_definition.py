"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#UpdatedSkillDefinition``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.skill_definition


class UpdatedSkillDefinition(TypedDict, closed=True):
    optional_value: NotRequired[
        "capo_bedrock_agentcore_control.types.skill_definition.SkillDefinition"
    ]
    """<p>The updated skill definition value.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdatedSkillDefinition) -> dict:
    out: dict = {}
    if "optional_value" in value:
        import capo_bedrock_agentcore_control.types.skill_definition

        out["optionalValue"] = (
            capo_bedrock_agentcore_control.types.skill_definition._serialize_json(
                value["optional_value"]
            )
        )
    return out
