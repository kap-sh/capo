"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#ToolDescriptionInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.recommendation_tool_name
    import capo_bedrock_agentcore.types.tool_description_config


class ToolDescriptionInput(TypedDict, closed=True):
    tool_name: (
        "capo_bedrock_agentcore.types.recommendation_tool_name.RecommendationToolName"
    )
    """<p>The name of the tool.</p>"""
    tool_description: (
        "capo_bedrock_agentcore.types.tool_description_config.ToolDescriptionConfig"
    )
    """<p>The current description of the tool to optimize.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ToolDescriptionInput) -> dict:
    out: dict = {}
    out["toolName"] = value["tool_name"]
    import capo_bedrock_agentcore.types.tool_description_config

    out["toolDescription"] = (
        capo_bedrock_agentcore.types.tool_description_config._serialize_json(
            value["tool_description"]
        )
    )
    return out


def _deserialize_json(data: dict) -> ToolDescriptionInput:
    out: ToolDescriptionInput = {}  # type: ignore[typeddict-item]
    if data.get("toolName") is not None:
        out["tool_name"] = data["toolName"]
    else:
        out["tool_name"] = ""
    if data.get("toolDescription") is not None:
        import capo_bedrock_agentcore.types.tool_description_config

        out["tool_description"] = (
            capo_bedrock_agentcore.types.tool_description_config._deserialize_json(
                data["toolDescription"]
            )
        )
    else:
        out["tool_description"] = {"$unknown": {"name": ""}}
    return out


def _redact_sensitive(value: ToolDescriptionInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "tool_description" in value:
        import capo_bedrock_agentcore.types.tool_description_config

        out["tool_description"] = (
            capo_bedrock_agentcore.types.tool_description_config._redact_sensitive(
                value["tool_description"]
            )
        )
    return out
