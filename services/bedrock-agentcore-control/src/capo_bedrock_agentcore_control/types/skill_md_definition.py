"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#SkillMdDefinition``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.inline_content


class SkillMdDefinition(TypedDict, closed=True):
    inline_content: NotRequired[
        "capo_bedrock_agentcore_control.types.inline_content.InlineContent"
    ]
    """<p>The markdown content describing the agent's skills in a human-readable format.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SkillMdDefinition) -> dict:
    out: dict = {}
    if "inline_content" in value:
        out["inlineContent"] = value["inline_content"]
    return out


def _deserialize_json(data: dict) -> SkillMdDefinition:
    out: SkillMdDefinition = {}  # type: ignore[typeddict-item]
    if data.get("inlineContent") is not None:
        out["inline_content"] = data["inlineContent"]
    return out
