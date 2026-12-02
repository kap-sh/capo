"""Generated from Smithy shape ``com.amazonaws.workspaces#AgenticConnectorToolNames``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.agentic_connector_tool_name

AgenticConnectorToolNames: TypeAlias = list[
    "capo_workspaces.types.agentic_connector_tool_name.AgenticConnectorToolName"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AgenticConnectorToolNames) -> list:
    return list(value)


def deserialize_aws_json_1_1(data: list) -> AgenticConnectorToolNames:
    return [item for item in data if item is not None]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AgenticConnectorToolNames) -> list:
    return list(value)


def deserialize_cbor(data: list) -> AgenticConnectorToolNames:
    return [item for item in data if item is not None]
