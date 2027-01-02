"""Generated from Smithy shape ``com.amazonaws.agentregistrycontrol#SourceDetails``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_agent_registry_control.errors import DeserializationError, SerializationError
from capo_agent_registry_control.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_agent_registry_control.types.agent_core_gateway_source_details
    import capo_agent_registry_control.types.agent_core_runtime_source_details
    import capo_agent_registry_control.types.dev_ops_agent_agent_space_source_details
    import capo_agent_registry_control.types.eks_deployment_source_details
    import capo_agent_registry_control.types.quick_agent_source_details


class SourceDetailsAgentcoreRuntimeMember(TypedDict, closed=True):
    agentcoreRuntime: "capo_agent_registry_control.types.agent_core_runtime_source_details.AgentCoreRuntimeSourceDetails"


class SourceDetailsAgentcoreGatewayMember(TypedDict, closed=True):
    agentcoreGateway: "capo_agent_registry_control.types.agent_core_gateway_source_details.AgentCoreGatewaySourceDetails"


class SourceDetailsQuickAgentMember(TypedDict, closed=True):
    quickAgent: "capo_agent_registry_control.types.quick_agent_source_details.QuickAgentSourceDetails"


class SourceDetailsDevopsAgentAgentSpaceMember(TypedDict, closed=True):
    devopsAgentAgentSpace: "capo_agent_registry_control.types.dev_ops_agent_agent_space_source_details.DevOpsAgentAgentSpaceSourceDetails"


class SourceDetailsEksDeploymentMember(TypedDict, closed=True):
    eksDeployment: "capo_agent_registry_control.types.eks_deployment_source_details.EksDeploymentSourceDetails"


SourceDetails: TypeAlias = (
    SourceDetailsAgentcoreRuntimeMember
    | SourceDetailsAgentcoreGatewayMember
    | SourceDetailsQuickAgentMember
    | SourceDetailsDevopsAgentAgentSpaceMember
    | SourceDetailsEksDeploymentMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: SourceDetails) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"SourceDetails: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "agentcoreRuntime" in value:
        import capo_agent_registry_control.types.agent_core_runtime_source_details

        return {
            "agentcoreRuntime": capo_agent_registry_control.types.agent_core_runtime_source_details._serialize_json(
                value["agentcoreRuntime"]
            )
        }
    elif "agentcoreGateway" in value:
        import capo_agent_registry_control.types.agent_core_gateway_source_details

        return {
            "agentcoreGateway": capo_agent_registry_control.types.agent_core_gateway_source_details._serialize_json(
                value["agentcoreGateway"]
            )
        }
    elif "quickAgent" in value:
        import capo_agent_registry_control.types.quick_agent_source_details

        return {
            "quickAgent": capo_agent_registry_control.types.quick_agent_source_details._serialize_json(
                value["quickAgent"]
            )
        }
    elif "devopsAgentAgentSpace" in value:
        import capo_agent_registry_control.types.dev_ops_agent_agent_space_source_details

        return {
            "devopsAgentAgentSpace": capo_agent_registry_control.types.dev_ops_agent_agent_space_source_details._serialize_json(
                value["devopsAgentAgentSpace"]
            )
        }
    elif "eksDeployment" in value:
        import capo_agent_registry_control.types.eks_deployment_source_details

        return {
            "eksDeployment": capo_agent_registry_control.types.eks_deployment_source_details._serialize_json(
                value["eksDeployment"]
            )
        }
    else:
        raise SerializationError("SourceDetails: no variant present")


def _deserialize_json(data: dict) -> SourceDetails:
    if data.get("agentcoreRuntime") is not None:
        import capo_agent_registry_control.types.agent_core_runtime_source_details

        return {
            "agentcoreRuntime": capo_agent_registry_control.types.agent_core_runtime_source_details._deserialize_json(
                data["agentcoreRuntime"]
            )
        }
    elif data.get("agentcoreGateway") is not None:
        import capo_agent_registry_control.types.agent_core_gateway_source_details

        return {
            "agentcoreGateway": capo_agent_registry_control.types.agent_core_gateway_source_details._deserialize_json(
                data["agentcoreGateway"]
            )
        }
    elif data.get("quickAgent") is not None:
        import capo_agent_registry_control.types.quick_agent_source_details

        return {
            "quickAgent": capo_agent_registry_control.types.quick_agent_source_details._deserialize_json(
                data["quickAgent"]
            )
        }
    elif data.get("devopsAgentAgentSpace") is not None:
        import capo_agent_registry_control.types.dev_ops_agent_agent_space_source_details

        return {
            "devopsAgentAgentSpace": capo_agent_registry_control.types.dev_ops_agent_agent_space_source_details._deserialize_json(
                data["devopsAgentAgentSpace"]
            )
        }
    elif data.get("eksDeployment") is not None:
        import capo_agent_registry_control.types.eks_deployment_source_details

        return {
            "eksDeployment": capo_agent_registry_control.types.eks_deployment_source_details._deserialize_json(
                data["eksDeployment"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("SourceDetails: no recognized variant key")
