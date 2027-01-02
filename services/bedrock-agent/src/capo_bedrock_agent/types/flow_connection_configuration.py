"""Generated from Smithy shape ``com.amazonaws.bedrockagent#FlowConnectionConfiguration``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agent.errors import DeserializationError, SerializationError
from capo_bedrock_agent.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agent.types.flow_conditional_connection_configuration
    import capo_bedrock_agent.types.flow_data_connection_configuration


class FlowConnectionConfigurationDataMember(TypedDict, closed=True):
    data: "capo_bedrock_agent.types.flow_data_connection_configuration.FlowDataConnectionConfiguration"


class FlowConnectionConfigurationConditionalMember(TypedDict, closed=True):
    conditional: "capo_bedrock_agent.types.flow_conditional_connection_configuration.FlowConditionalConnectionConfiguration"


FlowConnectionConfiguration: TypeAlias = (
    FlowConnectionConfigurationDataMember
    | FlowConnectionConfigurationConditionalMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: FlowConnectionConfiguration) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"FlowConnectionConfiguration: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "data" in value:
        import capo_bedrock_agent.types.flow_data_connection_configuration

        return {
            "data": capo_bedrock_agent.types.flow_data_connection_configuration._serialize_json(
                value["data"]
            )
        }
    elif "conditional" in value:
        import capo_bedrock_agent.types.flow_conditional_connection_configuration

        return {
            "conditional": capo_bedrock_agent.types.flow_conditional_connection_configuration._serialize_json(
                value["conditional"]
            )
        }
    else:
        raise SerializationError("FlowConnectionConfiguration: no variant present")


def _deserialize_json(data: dict) -> FlowConnectionConfiguration:
    if data.get("data") is not None:
        import capo_bedrock_agent.types.flow_data_connection_configuration

        return {
            "data": capo_bedrock_agent.types.flow_data_connection_configuration._deserialize_json(
                data["data"]
            )
        }
    elif data.get("conditional") is not None:
        import capo_bedrock_agent.types.flow_conditional_connection_configuration

        return {
            "conditional": capo_bedrock_agent.types.flow_conditional_connection_configuration._deserialize_json(
                data["conditional"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "FlowConnectionConfiguration: no recognized variant key"
        )
