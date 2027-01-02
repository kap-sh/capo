"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#TargetDefinition``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_cloudwatchomni.errors import DeserializationError, SerializationError
from capo_cloudwatchomni.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.agent_core_runtime_definition
    import capo_cloudwatchomni.types.https_endpoint_definition


class TargetDefinitionAgentCoreRuntimeMember(TypedDict, closed=True):
    agentCoreRuntime: "capo_cloudwatchomni.types.agent_core_runtime_definition.AgentCoreRuntimeDefinition"


class TargetDefinitionHttpsEndpointMember(TypedDict, closed=True):
    httpsEndpoint: (
        "capo_cloudwatchomni.types.https_endpoint_definition.HttpsEndpointDefinition"
    )


class TargetDefinitionCustomMember(TypedDict, closed=True):
    custom: "None"


TargetDefinition: TypeAlias = (
    TargetDefinitionAgentCoreRuntimeMember
    | TargetDefinitionHttpsEndpointMember
    | TargetDefinitionCustomMember
    | UnknownUnionMember
)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TargetDefinition) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"TargetDefinition: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "agentCoreRuntime" in value:
        import capo_cloudwatchomni.types.agent_core_runtime_definition

        return {
            "agentCoreRuntime": capo_cloudwatchomni.types.agent_core_runtime_definition._serialize_cbor(
                value["agentCoreRuntime"]
            )
        }
    elif "httpsEndpoint" in value:
        import capo_cloudwatchomni.types.https_endpoint_definition

        return {
            "httpsEndpoint": capo_cloudwatchomni.types.https_endpoint_definition._serialize_cbor(
                value["httpsEndpoint"]
            )
        }
    elif "custom" in value:
        return {"custom": {}}
    else:
        raise SerializationError("TargetDefinition: no variant present")


def _deserialize_cbor(data: dict) -> TargetDefinition:
    if data.get("agentCoreRuntime") is not None:
        import capo_cloudwatchomni.types.agent_core_runtime_definition

        return {
            "agentCoreRuntime": capo_cloudwatchomni.types.agent_core_runtime_definition._deserialize_cbor(
                data["agentCoreRuntime"]
            )
        }
    elif data.get("httpsEndpoint") is not None:
        import capo_cloudwatchomni.types.https_endpoint_definition

        return {
            "httpsEndpoint": capo_cloudwatchomni.types.https_endpoint_definition._deserialize_cbor(
                data["httpsEndpoint"]
            )
        }
    elif data.get("custom") is not None:
        return {"custom": None}
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("TargetDefinition: no recognized variant key")
