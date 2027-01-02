"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#HarnessModelConfiguration``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agentcore.errors import SerializationError
from capo_bedrock_agentcore.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.harness_bedrock_model_config
    import capo_bedrock_agentcore.types.harness_gemini_model_config
    import capo_bedrock_agentcore.types.harness_lite_llm_model_config
    import capo_bedrock_agentcore.types.harness_open_ai_model_config


class HarnessModelConfigurationBedrockModelConfigMember(TypedDict, closed=True):
    bedrockModelConfig: "capo_bedrock_agentcore.types.harness_bedrock_model_config.HarnessBedrockModelConfig"


class HarnessModelConfigurationOpenAiModelConfigMember(TypedDict, closed=True):
    openAiModelConfig: "capo_bedrock_agentcore.types.harness_open_ai_model_config.HarnessOpenAiModelConfig"


class HarnessModelConfigurationGeminiModelConfigMember(TypedDict, closed=True):
    geminiModelConfig: "capo_bedrock_agentcore.types.harness_gemini_model_config.HarnessGeminiModelConfig"


class HarnessModelConfigurationLiteLlmModelConfigMember(TypedDict, closed=True):
    liteLlmModelConfig: "capo_bedrock_agentcore.types.harness_lite_llm_model_config.HarnessLiteLlmModelConfig"


HarnessModelConfiguration: TypeAlias = (
    HarnessModelConfigurationBedrockModelConfigMember
    | HarnessModelConfigurationOpenAiModelConfigMember
    | HarnessModelConfigurationGeminiModelConfigMember
    | HarnessModelConfigurationLiteLlmModelConfigMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: HarnessModelConfiguration) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"HarnessModelConfiguration: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "bedrockModelConfig" in value:
        import capo_bedrock_agentcore.types.harness_bedrock_model_config

        return {
            "bedrockModelConfig": capo_bedrock_agentcore.types.harness_bedrock_model_config._serialize_json(
                value["bedrockModelConfig"]
            )
        }
    elif "openAiModelConfig" in value:
        import capo_bedrock_agentcore.types.harness_open_ai_model_config

        return {
            "openAiModelConfig": capo_bedrock_agentcore.types.harness_open_ai_model_config._serialize_json(
                value["openAiModelConfig"]
            )
        }
    elif "geminiModelConfig" in value:
        import capo_bedrock_agentcore.types.harness_gemini_model_config

        return {
            "geminiModelConfig": capo_bedrock_agentcore.types.harness_gemini_model_config._serialize_json(
                value["geminiModelConfig"]
            )
        }
    elif "liteLlmModelConfig" in value:
        import capo_bedrock_agentcore.types.harness_lite_llm_model_config

        return {
            "liteLlmModelConfig": capo_bedrock_agentcore.types.harness_lite_llm_model_config._serialize_json(
                value["liteLlmModelConfig"]
            )
        }
    else:
        raise SerializationError("HarnessModelConfiguration: no variant present")


def _redact_sensitive(value: HarnessModelConfiguration) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "openAiModelConfig" in value:
        import capo_bedrock_agentcore.types.harness_open_ai_model_config

        out["openAiModelConfig"] = (
            capo_bedrock_agentcore.types.harness_open_ai_model_config._redact_sensitive(
                value["openAiModelConfig"]
            )
        )
    if "liteLlmModelConfig" in value:
        import capo_bedrock_agentcore.types.harness_lite_llm_model_config

        out["liteLlmModelConfig"] = (
            capo_bedrock_agentcore.types.harness_lite_llm_model_config._redact_sensitive(
                value["liteLlmModelConfig"]
            )
        )
    return out
