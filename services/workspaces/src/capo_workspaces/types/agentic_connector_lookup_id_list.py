"""Generated from Smithy shape ``com.amazonaws.workspaces#AgenticConnectorLookupIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.agentic_connector_id

AgenticConnectorLookupIdList: TypeAlias = list[
    "capo_workspaces.types.agentic_connector_id.AgenticConnectorId"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AgenticConnectorLookupIdList) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: AgenticConnectorLookupIdList) -> list:
    return list(value)
