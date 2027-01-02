"""Generated from Smithy shape ``com.amazonaws.workspaces#AgenticConnectorArguments``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.agentic_connector_argument

AgenticConnectorArguments: TypeAlias = list[
    "capo_workspaces.types.agentic_connector_argument.AgenticConnectorArgument"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AgenticConnectorArguments:
    return [item for item in data if item is not None]


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> AgenticConnectorArguments:
    return [item for item in data if item is not None]
