"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#RecommendationConfig``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agentcore.errors import DeserializationError, SerializationError
from capo_bedrock_agentcore.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.system_prompt_recommendation_config
    import capo_bedrock_agentcore.types.tool_description_recommendation_config


class RecommendationConfigSystemPromptRecommendationConfigMember(
    TypedDict, closed=True
):
    systemPromptRecommendationConfig: "capo_bedrock_agentcore.types.system_prompt_recommendation_config.SystemPromptRecommendationConfig"


class RecommendationConfigToolDescriptionRecommendationConfigMember(
    TypedDict, closed=True
):
    toolDescriptionRecommendationConfig: "capo_bedrock_agentcore.types.tool_description_recommendation_config.ToolDescriptionRecommendationConfig"


RecommendationConfig: TypeAlias = (
    RecommendationConfigSystemPromptRecommendationConfigMember
    | RecommendationConfigToolDescriptionRecommendationConfigMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: RecommendationConfig) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"RecommendationConfig: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "systemPromptRecommendationConfig" in value:
        import capo_bedrock_agentcore.types.system_prompt_recommendation_config

        return {
            "systemPromptRecommendationConfig": capo_bedrock_agentcore.types.system_prompt_recommendation_config._serialize_json(
                value["systemPromptRecommendationConfig"]
            )
        }
    elif "toolDescriptionRecommendationConfig" in value:
        import capo_bedrock_agentcore.types.tool_description_recommendation_config

        return {
            "toolDescriptionRecommendationConfig": capo_bedrock_agentcore.types.tool_description_recommendation_config._serialize_json(
                value["toolDescriptionRecommendationConfig"]
            )
        }
    else:
        raise SerializationError("RecommendationConfig: no variant present")


def _deserialize_json(data: dict) -> RecommendationConfig:
    if data.get("systemPromptRecommendationConfig") is not None:
        import capo_bedrock_agentcore.types.system_prompt_recommendation_config

        return {
            "systemPromptRecommendationConfig": capo_bedrock_agentcore.types.system_prompt_recommendation_config._deserialize_json(
                data["systemPromptRecommendationConfig"]
            )
        }
    elif data.get("toolDescriptionRecommendationConfig") is not None:
        import capo_bedrock_agentcore.types.tool_description_recommendation_config

        return {
            "toolDescriptionRecommendationConfig": capo_bedrock_agentcore.types.tool_description_recommendation_config._deserialize_json(
                data["toolDescriptionRecommendationConfig"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("RecommendationConfig: no recognized variant key")


def _redact_sensitive(value: RecommendationConfig) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "systemPromptRecommendationConfig" in value:
        import capo_bedrock_agentcore.types.system_prompt_recommendation_config

        out["systemPromptRecommendationConfig"] = (
            capo_bedrock_agentcore.types.system_prompt_recommendation_config._redact_sensitive(
                value["systemPromptRecommendationConfig"]
            )
        )
    if "toolDescriptionRecommendationConfig" in value:
        import capo_bedrock_agentcore.types.tool_description_recommendation_config

        out["toolDescriptionRecommendationConfig"] = (
            capo_bedrock_agentcore.types.tool_description_recommendation_config._redact_sensitive(
                value["toolDescriptionRecommendationConfig"]
            )
        )
    return out
