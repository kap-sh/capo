"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#HarnessToolConfiguration``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agentcore_control.errors import (
    DeserializationError,
    SerializationError,
)
from capo_bedrock_agentcore_control.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.harness_agent_core_browser_config
    import capo_bedrock_agentcore_control.types.harness_agent_core_code_interpreter_config
    import capo_bedrock_agentcore_control.types.harness_agent_core_gateway_config
    import capo_bedrock_agentcore_control.types.harness_inline_function_config
    import capo_bedrock_agentcore_control.types.harness_remote_mcp_config


class HarnessToolConfigurationRemoteMcpMember(TypedDict, closed=True):
    remoteMcp: "capo_bedrock_agentcore_control.types.harness_remote_mcp_config.HarnessRemoteMcpConfig"


class HarnessToolConfigurationAgentCoreBrowserMember(TypedDict, closed=True):
    agentCoreBrowser: "capo_bedrock_agentcore_control.types.harness_agent_core_browser_config.HarnessAgentCoreBrowserConfig"


class HarnessToolConfigurationAgentCoreGatewayMember(TypedDict, closed=True):
    agentCoreGateway: "capo_bedrock_agentcore_control.types.harness_agent_core_gateway_config.HarnessAgentCoreGatewayConfig"


class HarnessToolConfigurationInlineFunctionMember(TypedDict, closed=True):
    inlineFunction: "capo_bedrock_agentcore_control.types.harness_inline_function_config.HarnessInlineFunctionConfig"


class HarnessToolConfigurationAgentCoreCodeInterpreterMember(TypedDict, closed=True):
    agentCoreCodeInterpreter: "capo_bedrock_agentcore_control.types.harness_agent_core_code_interpreter_config.HarnessAgentCoreCodeInterpreterConfig"


HarnessToolConfiguration: TypeAlias = (
    HarnessToolConfigurationRemoteMcpMember
    | HarnessToolConfigurationAgentCoreBrowserMember
    | HarnessToolConfigurationAgentCoreGatewayMember
    | HarnessToolConfigurationInlineFunctionMember
    | HarnessToolConfigurationAgentCoreCodeInterpreterMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: HarnessToolConfiguration) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"HarnessToolConfiguration: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "remoteMcp" in value:
        import capo_bedrock_agentcore_control.types.harness_remote_mcp_config

        return {
            "remoteMcp": capo_bedrock_agentcore_control.types.harness_remote_mcp_config._serialize_json(
                value["remoteMcp"]
            )
        }
    elif "agentCoreBrowser" in value:
        import capo_bedrock_agentcore_control.types.harness_agent_core_browser_config

        return {
            "agentCoreBrowser": capo_bedrock_agentcore_control.types.harness_agent_core_browser_config._serialize_json(
                value["agentCoreBrowser"]
            )
        }
    elif "agentCoreGateway" in value:
        import capo_bedrock_agentcore_control.types.harness_agent_core_gateway_config

        return {
            "agentCoreGateway": capo_bedrock_agentcore_control.types.harness_agent_core_gateway_config._serialize_json(
                value["agentCoreGateway"]
            )
        }
    elif "inlineFunction" in value:
        import capo_bedrock_agentcore_control.types.harness_inline_function_config

        return {
            "inlineFunction": capo_bedrock_agentcore_control.types.harness_inline_function_config._serialize_json(
                value["inlineFunction"]
            )
        }
    elif "agentCoreCodeInterpreter" in value:
        import capo_bedrock_agentcore_control.types.harness_agent_core_code_interpreter_config

        return {
            "agentCoreCodeInterpreter": capo_bedrock_agentcore_control.types.harness_agent_core_code_interpreter_config._serialize_json(
                value["agentCoreCodeInterpreter"]
            )
        }
    else:
        raise SerializationError("HarnessToolConfiguration: no variant present")


def _deserialize_json(data: dict) -> HarnessToolConfiguration:
    if data.get("remoteMcp") is not None:
        import capo_bedrock_agentcore_control.types.harness_remote_mcp_config

        return {
            "remoteMcp": capo_bedrock_agentcore_control.types.harness_remote_mcp_config._deserialize_json(
                data["remoteMcp"]
            )
        }
    elif data.get("agentCoreBrowser") is not None:
        import capo_bedrock_agentcore_control.types.harness_agent_core_browser_config

        return {
            "agentCoreBrowser": capo_bedrock_agentcore_control.types.harness_agent_core_browser_config._deserialize_json(
                data["agentCoreBrowser"]
            )
        }
    elif data.get("agentCoreGateway") is not None:
        import capo_bedrock_agentcore_control.types.harness_agent_core_gateway_config

        return {
            "agentCoreGateway": capo_bedrock_agentcore_control.types.harness_agent_core_gateway_config._deserialize_json(
                data["agentCoreGateway"]
            )
        }
    elif data.get("inlineFunction") is not None:
        import capo_bedrock_agentcore_control.types.harness_inline_function_config

        return {
            "inlineFunction": capo_bedrock_agentcore_control.types.harness_inline_function_config._deserialize_json(
                data["inlineFunction"]
            )
        }
    elif data.get("agentCoreCodeInterpreter") is not None:
        import capo_bedrock_agentcore_control.types.harness_agent_core_code_interpreter_config

        return {
            "agentCoreCodeInterpreter": capo_bedrock_agentcore_control.types.harness_agent_core_code_interpreter_config._deserialize_json(
                data["agentCoreCodeInterpreter"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "HarnessToolConfiguration: no recognized variant key"
        )


def _redact_sensitive(value: HarnessToolConfiguration) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "remoteMcp" in value:
        import capo_bedrock_agentcore_control.types.harness_remote_mcp_config

        out["remoteMcp"] = (
            capo_bedrock_agentcore_control.types.harness_remote_mcp_config._redact_sensitive(
                value["remoteMcp"]
            )
        )
    if "agentCoreGateway" in value:
        import capo_bedrock_agentcore_control.types.harness_agent_core_gateway_config

        out["agentCoreGateway"] = (
            capo_bedrock_agentcore_control.types.harness_agent_core_gateway_config._redact_sensitive(
                value["agentCoreGateway"]
            )
        )
    if "inlineFunction" in value:
        import capo_bedrock_agentcore_control.types.harness_inline_function_config

        out["inlineFunction"] = (
            capo_bedrock_agentcore_control.types.harness_inline_function_config._redact_sensitive(
                value["inlineFunction"]
            )
        )
    return out
