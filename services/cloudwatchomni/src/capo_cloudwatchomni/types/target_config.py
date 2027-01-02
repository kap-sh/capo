"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#TargetConfig``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_cloudwatchomni.errors import DeserializationError, SerializationError
from capo_cloudwatchomni.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.agent_core_runtime_target
    import capo_cloudwatchomni.types.custom_target
    import capo_cloudwatchomni.types.https_endpoint_target


class TargetConfigAgentCoreRuntimeMember(TypedDict, closed=True):
    agentCoreRuntime: (
        "capo_cloudwatchomni.types.agent_core_runtime_target.AgentCoreRuntimeTarget"
    )


class TargetConfigHttpsEndpointMember(TypedDict, closed=True):
    httpsEndpoint: "capo_cloudwatchomni.types.https_endpoint_target.HttpsEndpointTarget"


class TargetConfigCustomMember(TypedDict, closed=True):
    custom: "capo_cloudwatchomni.types.custom_target.CustomTarget"


TargetConfig: TypeAlias = (
    TargetConfigAgentCoreRuntimeMember
    | TargetConfigHttpsEndpointMember
    | TargetConfigCustomMember
    | UnknownUnionMember
)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TargetConfig) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"TargetConfig: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "agentCoreRuntime" in value:
        import capo_cloudwatchomni.types.agent_core_runtime_target

        return {
            "agentCoreRuntime": capo_cloudwatchomni.types.agent_core_runtime_target._serialize_cbor(
                value["agentCoreRuntime"]
            )
        }
    elif "httpsEndpoint" in value:
        import capo_cloudwatchomni.types.https_endpoint_target

        return {
            "httpsEndpoint": capo_cloudwatchomni.types.https_endpoint_target._serialize_cbor(
                value["httpsEndpoint"]
            )
        }
    elif "custom" in value:
        import capo_cloudwatchomni.types.custom_target

        return {
            "custom": capo_cloudwatchomni.types.custom_target._serialize_cbor(
                value["custom"]
            )
        }
    else:
        raise SerializationError("TargetConfig: no variant present")


def _deserialize_cbor(data: dict) -> TargetConfig:
    if data.get("agentCoreRuntime") is not None:
        import capo_cloudwatchomni.types.agent_core_runtime_target

        return {
            "agentCoreRuntime": capo_cloudwatchomni.types.agent_core_runtime_target._deserialize_cbor(
                data["agentCoreRuntime"]
            )
        }
    elif data.get("httpsEndpoint") is not None:
        import capo_cloudwatchomni.types.https_endpoint_target

        return {
            "httpsEndpoint": capo_cloudwatchomni.types.https_endpoint_target._deserialize_cbor(
                data["httpsEndpoint"]
            )
        }
    elif data.get("custom") is not None:
        import capo_cloudwatchomni.types.custom_target

        return {
            "custom": capo_cloudwatchomni.types.custom_target._deserialize_cbor(
                data["custom"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("TargetConfig: no recognized variant key")


def _redact_sensitive(value: TargetConfig) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "agentCoreRuntime" in value:
        import capo_cloudwatchomni.types.agent_core_runtime_target

        out["agentCoreRuntime"] = (
            capo_cloudwatchomni.types.agent_core_runtime_target._redact_sensitive(
                value["agentCoreRuntime"]
            )
        )
    return out
