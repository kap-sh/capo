"""Generated from Smithy shape ``com.amazonaws.workspaces#AgenticConnectorDetailList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.agentic_connector

AgenticConnectorDetailList: TypeAlias = list[
    "capo_workspaces.types.agentic_connector.AgenticConnector"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AgenticConnectorDetailList:
    import capo_workspaces.types.agentic_connector

    out: AgenticConnectorDetailList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workspaces.types.agentic_connector._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> AgenticConnectorDetailList:
    import capo_workspaces.types.agentic_connector

    out: AgenticConnectorDetailList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_workspaces.types.agentic_connector._deserialize_cbor(item))
    return out
