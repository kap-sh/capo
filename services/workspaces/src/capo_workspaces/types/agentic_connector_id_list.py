"""Generated from Smithy shape ``com.amazonaws.workspaces#AgenticConnectorIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.agentic_connector_id

AgenticConnectorIdList: TypeAlias = list[
    "capo_workspaces.types.agentic_connector_id.AgenticConnectorId"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AgenticConnectorIdList) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> AgenticConnectorIdList:
    return [item for item in data if item is not None]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AgenticConnectorIdList) -> list:
    return list(value)


def _deserialize_cbor(data: list) -> AgenticConnectorIdList:
    return [item for item in data if item is not None]
