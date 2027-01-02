"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#InferenceTargetConfiguration``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agentcore_control.errors import (
    DeserializationError,
    SerializationError,
)
from capo_bedrock_agentcore_control.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.inference_connector_target_configuration
    import capo_bedrock_agentcore_control.types.inference_provider_target_configuration


class InferenceTargetConfigurationConnectorMember(TypedDict, closed=True):
    connector: "capo_bedrock_agentcore_control.types.inference_connector_target_configuration.InferenceConnectorTargetConfiguration"


class InferenceTargetConfigurationProviderMember(TypedDict, closed=True):
    provider: "capo_bedrock_agentcore_control.types.inference_provider_target_configuration.InferenceProviderTargetConfiguration"


InferenceTargetConfiguration: TypeAlias = (
    InferenceTargetConfigurationConnectorMember
    | InferenceTargetConfigurationProviderMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: InferenceTargetConfiguration) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"InferenceTargetConfiguration: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "connector" in value:
        import capo_bedrock_agentcore_control.types.inference_connector_target_configuration

        return {
            "connector": capo_bedrock_agentcore_control.types.inference_connector_target_configuration._serialize_json(
                value["connector"]
            )
        }
    elif "provider" in value:
        import capo_bedrock_agentcore_control.types.inference_provider_target_configuration

        return {
            "provider": capo_bedrock_agentcore_control.types.inference_provider_target_configuration._serialize_json(
                value["provider"]
            )
        }
    else:
        raise SerializationError("InferenceTargetConfiguration: no variant present")


def _deserialize_json(data: dict) -> InferenceTargetConfiguration:
    if data.get("connector") is not None:
        import capo_bedrock_agentcore_control.types.inference_connector_target_configuration

        return {
            "connector": capo_bedrock_agentcore_control.types.inference_connector_target_configuration._deserialize_json(
                data["connector"]
            )
        }
    elif data.get("provider") is not None:
        import capo_bedrock_agentcore_control.types.inference_provider_target_configuration

        return {
            "provider": capo_bedrock_agentcore_control.types.inference_provider_target_configuration._deserialize_json(
                data["provider"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "InferenceTargetConfiguration: no recognized variant key"
        )
