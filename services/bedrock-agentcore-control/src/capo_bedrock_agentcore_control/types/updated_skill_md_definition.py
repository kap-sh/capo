"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#UpdatedSkillMdDefinition``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.skill_md_definition


class UpdatedSkillMdDefinition(TypedDict, closed=True):
    optional_value: NotRequired[
        "capo_bedrock_agentcore_control.types.skill_md_definition.SkillMdDefinition"
    ]
    """<p>The updated skill markdown definition value.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdatedSkillMdDefinition) -> dict:
    out: dict = {}
    if "optional_value" in value:
        import capo_bedrock_agentcore_control.types.skill_md_definition

        out["optionalValue"] = (
            capo_bedrock_agentcore_control.types.skill_md_definition._serialize_json(
                value["optional_value"]
            )
        )
    return out
