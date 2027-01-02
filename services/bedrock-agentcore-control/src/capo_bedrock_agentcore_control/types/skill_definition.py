"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#SkillDefinition``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.inline_content
    import capo_bedrock_agentcore_control.types.schema_version


class SkillDefinition(TypedDict, closed=True):
    schema_version: NotRequired[
        "capo_bedrock_agentcore_control.types.schema_version.SchemaVersion"
    ]
    """<p>The version of the skill definition schema.</p>"""
    inline_content: NotRequired[
        "capo_bedrock_agentcore_control.types.inline_content.InlineContent"
    ]
    """<p>The JSON content containing the structured skill definition.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SkillDefinition) -> dict:
    out: dict = {}
    if "schema_version" in value:
        out["schemaVersion"] = value["schema_version"]
    if "inline_content" in value:
        out["inlineContent"] = value["inline_content"]
    return out


def _deserialize_json(data: dict) -> SkillDefinition:
    out: SkillDefinition = {}  # type: ignore[typeddict-item]
    if data.get("schemaVersion") is not None:
        out["schema_version"] = data["schemaVersion"]
    if data.get("inlineContent") is not None:
        out["inline_content"] = data["inlineContent"]
    return out
