"""Generated from Smithy shape ``com.amazonaws.workspaces#AgenticConnectorLookupIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.agentic_connector_id

AgenticConnectorLookupIdList: TypeAlias = list[
    "capo_workspaces.types.agentic_connector_id.AgenticConnectorId"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AgenticConnectorLookupIdList) -> list:
    return list(value)


def deserialize_aws_json_1_1(data: list) -> AgenticConnectorLookupIdList:
    return [item for item in data if item is not None]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AgenticConnectorLookupIdList) -> list:
    return list(value)


def deserialize_cbor(data: list) -> AgenticConnectorLookupIdList:
    return [item for item in data if item is not None]
