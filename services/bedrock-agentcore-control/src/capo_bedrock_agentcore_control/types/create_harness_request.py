"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#CreateHarnessRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.authorizer_configuration
    import capo_bedrock_agentcore_control.types.client_token
    import capo_bedrock_agentcore_control.types.environment_variables_map
    import capo_bedrock_agentcore_control.types.harness_allowed_tools
    import capo_bedrock_agentcore_control.types.harness_environment_artifact
    import capo_bedrock_agentcore_control.types.harness_environment_provider_request
    import capo_bedrock_agentcore_control.types.harness_hooks
    import capo_bedrock_agentcore_control.types.harness_memory_configuration
    import capo_bedrock_agentcore_control.types.harness_model_configuration
    import capo_bedrock_agentcore_control.types.harness_name
    import capo_bedrock_agentcore_control.types.harness_skills
    import capo_bedrock_agentcore_control.types.harness_system_prompt
    import capo_bedrock_agentcore_control.types.harness_tools
    import capo_bedrock_agentcore_control.types.harness_truncation_configuration
    import capo_bedrock_agentcore_control.types.role_arn
    import capo_bedrock_agentcore_control.types.tags_map


class CreateHarnessRequest(TypedDict, closed=True):
    harness_name: "capo_bedrock_agentcore_control.types.harness_name.HarnessName"
    """<p>The name of the harness. Must start with a letter and contain only alphanumeric characters and underscores.</p>"""
    client_token: NotRequired[
        "capo_bedrock_agentcore_control.types.client_token.ClientToken"
    ]
    """<p>A unique, case-sensitive identifier to ensure idempotency of the request.</p>"""
    execution_role_arn: "capo_bedrock_agentcore_control.types.role_arn.RoleArn"
    """<p>The ARN of the IAM role that the harness assumes when running. This role must have permissions for the services the agent needs to access, such as Amazon Bedrock for model invocation.</p>"""
    environment: NotRequired[
        "capo_bedrock_agentcore_control.types.harness_environment_provider_request.HarnessEnvironmentProviderRequest"
    ]
    """<p>The compute environment configuration for the harness, including network and lifecycle settings.</p>"""
    environment_artifact: NotRequired[
        "capo_bedrock_agentcore_control.types.harness_environment_artifact.HarnessEnvironmentArtifact"
    ]
    """<p>The environment artifact for the harness, such as a custom container image containing additional dependencies.</p>"""
    environment_variables: NotRequired[
        "capo_bedrock_agentcore_control.types.environment_variables_map.EnvironmentVariablesMap"
    ]
    """<p>Environment variables to set in the harness runtime environment.</p>"""
    authorizer_configuration: NotRequired[
        "capo_bedrock_agentcore_control.types.authorizer_configuration.AuthorizerConfiguration"
    ]
    model: NotRequired[
        "capo_bedrock_agentcore_control.types.harness_model_configuration.HarnessModelConfiguration"
    ]
    """<p>The model configuration for the harness. Supports Amazon Bedrock, OpenAI, and Google Gemini model providers.</p>"""
    system_prompt: NotRequired[
        "capo_bedrock_agentcore_control.types.harness_system_prompt.HarnessSystemPrompt"
    ]
    """<p>The system prompt that defines the agent's behavior and instructions.</p>"""
    tools: NotRequired[
        "capo_bedrock_agentcore_control.types.harness_tools.HarnessTools"
    ]
    """<p>The tools available to the agent, such as remote MCP servers, AgentCore Gateway, AgentCore Browser, Code Interpreter, or inline functions.</p>"""
    skills: NotRequired[
        "capo_bedrock_agentcore_control.types.harness_skills.HarnessSkills"
    ]
    """<p>The skills available to the agent. Skills are bundles of files that the agent can pull into its context on demand.</p>"""
    allowed_tools: NotRequired[
        "capo_bedrock_agentcore_control.types.harness_allowed_tools.HarnessAllowedTools"
    ]
    """<p>The tools that the agent is allowed to use. Supports glob patterns such as * for all tools, @builtin for all built-in tools, or @serverName/toolName for specific MCP server tools.</p>"""
    memory: NotRequired[
        "capo_bedrock_agentcore_control.types.harness_memory_configuration.HarnessMemoryConfiguration"
    ]
    """<p>The AgentCore Memory configuration for persisting conversation context across sessions.</p>"""
    truncation: NotRequired[
        "capo_bedrock_agentcore_control.types.harness_truncation_configuration.HarnessTruncationConfiguration"
    ]
    """<p>The truncation configuration for managing conversation context when it exceeds model limits.</p>"""
    hooks: NotRequired[
        "capo_bedrock_agentcore_control.types.harness_hooks.HarnessHooks"
    ]
    """<p>The lifecycle hooks to run at defined points in the agent loop.</p>"""
    max_iterations: NotRequired["int"]
    """<p>The maximum number of iterations the agent loop can execute per invocation.</p>"""
    max_tokens: NotRequired["int"]
    """<p>The maximum total number of output tokens the agent can generate across all model calls within a single invocation.</p>"""
    timeout_seconds: NotRequired["int"]
    """<p>The maximum duration in seconds for the agent loop execution per invocation.</p>"""
    tags: NotRequired["capo_bedrock_agentcore_control.types.tags_map.TagsMap"]
    """<p>Tags to apply to the harness resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateHarnessRequest) -> dict:
    out: dict = {}
    out["harnessName"] = value["harness_name"]
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    out["executionRoleArn"] = value["execution_role_arn"]
    if "environment" in value:
        import capo_bedrock_agentcore_control.types.harness_environment_provider_request

        out["environment"] = (
            capo_bedrock_agentcore_control.types.harness_environment_provider_request._serialize_json(
                value["environment"]
            )
        )
    if "environment_artifact" in value:
        import capo_bedrock_agentcore_control.types.harness_environment_artifact

        out["environmentArtifact"] = (
            capo_bedrock_agentcore_control.types.harness_environment_artifact._serialize_json(
                value["environment_artifact"]
            )
        )
    if "environment_variables" in value:
        import capo_bedrock_agentcore_control.types.environment_variables_map

        out["environmentVariables"] = (
            capo_bedrock_agentcore_control.types.environment_variables_map._serialize_json(
                value["environment_variables"]
            )
        )
    if "authorizer_configuration" in value:
        import capo_bedrock_agentcore_control.types.authorizer_configuration

        out["authorizerConfiguration"] = (
            capo_bedrock_agentcore_control.types.authorizer_configuration._serialize_json(
                value["authorizer_configuration"]
            )
        )
    if "model" in value:
        import capo_bedrock_agentcore_control.types.harness_model_configuration

        out["model"] = (
            capo_bedrock_agentcore_control.types.harness_model_configuration._serialize_json(
                value["model"]
            )
        )
    if "system_prompt" in value:
        import capo_bedrock_agentcore_control.types.harness_system_prompt

        out["systemPrompt"] = (
            capo_bedrock_agentcore_control.types.harness_system_prompt._serialize_json(
                value["system_prompt"]
            )
        )
    if "tools" in value:
        import capo_bedrock_agentcore_control.types.harness_tools

        out["tools"] = (
            capo_bedrock_agentcore_control.types.harness_tools._serialize_json(
                value["tools"]
            )
        )
    if "skills" in value:
        import capo_bedrock_agentcore_control.types.harness_skills

        out["skills"] = (
            capo_bedrock_agentcore_control.types.harness_skills._serialize_json(
                value["skills"]
            )
        )
    if "allowed_tools" in value:
        import capo_bedrock_agentcore_control.types.harness_allowed_tools

        out["allowedTools"] = (
            capo_bedrock_agentcore_control.types.harness_allowed_tools._serialize_json(
                value["allowed_tools"]
            )
        )
    if "memory" in value:
        import capo_bedrock_agentcore_control.types.harness_memory_configuration

        out["memory"] = (
            capo_bedrock_agentcore_control.types.harness_memory_configuration._serialize_json(
                value["memory"]
            )
        )
    if "truncation" in value:
        import capo_bedrock_agentcore_control.types.harness_truncation_configuration

        out["truncation"] = (
            capo_bedrock_agentcore_control.types.harness_truncation_configuration._serialize_json(
                value["truncation"]
            )
        )
    if "hooks" in value:
        import capo_bedrock_agentcore_control.types.harness_hooks

        out["hooks"] = (
            capo_bedrock_agentcore_control.types.harness_hooks._serialize_json(
                value["hooks"]
            )
        )
    if "max_iterations" in value:
        out["maxIterations"] = value["max_iterations"]
    if "max_tokens" in value:
        out["maxTokens"] = value["max_tokens"]
    if "timeout_seconds" in value:
        out["timeoutSeconds"] = value["timeout_seconds"]
    if "tags" in value:
        import capo_bedrock_agentcore_control.types.tags_map

        out["tags"] = capo_bedrock_agentcore_control.types.tags_map._serialize_json(
            value["tags"]
        )
    return out


def _redact_sensitive(value: CreateHarnessRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "environment_variables" in value:
        out["environment_variables"] = "*** Sensitive Data Redacted ***"
    if "model" in value:
        import capo_bedrock_agentcore_control.types.harness_model_configuration

        out["model"] = (
            capo_bedrock_agentcore_control.types.harness_model_configuration._redact_sensitive(
                value["model"]
            )
        )
    if "system_prompt" in value:
        import capo_bedrock_agentcore_control.types.harness_system_prompt

        out["system_prompt"] = (
            capo_bedrock_agentcore_control.types.harness_system_prompt._redact_sensitive(
                value["system_prompt"]
            )
        )
    if "tools" in value:
        import capo_bedrock_agentcore_control.types.harness_tools

        out["tools"] = (
            capo_bedrock_agentcore_control.types.harness_tools._redact_sensitive(
                value["tools"]
            )
        )
    return out
