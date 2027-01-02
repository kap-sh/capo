"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#HarnessLiteLlmModelConfig``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.api_key_arn
    import capo_bedrock_agentcore.types.harness_lite_llm_api_base
    import capo_bedrock_agentcore.types.max_tokens
    import capo_bedrock_agentcore.types.model_id
    import capo_bedrock_agentcore.types.temperature
    import capo_bedrock_agentcore.types.top_p


class HarnessLiteLlmModelConfig(TypedDict, closed=True):
    model_id: "capo_bedrock_agentcore.types.model_id.ModelId"
    """<p>The LiteLLM model identifier (e.g., "anthropic/claude-3-sonnet").</p>"""
    api_key_arn: NotRequired["capo_bedrock_agentcore.types.api_key_arn.ApiKeyArn"]
    """<p>The ARN of the API key in AgentCore Identity for authenticating with the model provider.</p>"""
    api_base: NotRequired[
        "capo_bedrock_agentcore.types.harness_lite_llm_api_base.HarnessLiteLlmApiBase"
    ]
    """<p>The base URL for the model provider's API endpoint.</p>"""
    max_tokens: NotRequired["capo_bedrock_agentcore.types.max_tokens.MaxTokens"]
    """<p>The maximum number of tokens to allow in the generated response per iteration.</p>"""
    temperature: NotRequired["capo_bedrock_agentcore.types.temperature.Temperature"]
    """<p>The temperature to set when calling the model.</p>"""
    top_p: NotRequired["capo_bedrock_agentcore.types.top_p.TopP"]
    """<p>The topP set when calling the model.</p>"""
    additional_params: NotRequired["object"]
    """<p>Provider-specific parameters passed through to the model provider unchanged.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: HarnessLiteLlmModelConfig) -> dict:
    out: dict = {}
    out["modelId"] = value["model_id"]
    if "api_key_arn" in value:
        out["apiKeyArn"] = value["api_key_arn"]
    if "api_base" in value:
        out["apiBase"] = value["api_base"]
    if "max_tokens" in value:
        out["maxTokens"] = value["max_tokens"]
    if "temperature" in value:
        out["temperature"] = (
            "NaN"
            if value["temperature"] != value["temperature"]
            else "Infinity"
            if value["temperature"] == float("inf")
            else "-Infinity"
            if value["temperature"] == float("-inf")
            else value["temperature"]
        )
    if "top_p" in value:
        out["topP"] = (
            "NaN"
            if value["top_p"] != value["top_p"]
            else "Infinity"
            if value["top_p"] == float("inf")
            else "-Infinity"
            if value["top_p"] == float("-inf")
            else value["top_p"]
        )
    if "additional_params" in value:
        out["additionalParams"] = value["additional_params"]
    return out


def _redact_sensitive(value: HarnessLiteLlmModelConfig) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "api_base" in value:
        out["api_base"] = "*** Sensitive Data Redacted ***"
    return out
