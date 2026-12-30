"""Generated from Smithy shape ``com.amazonaws.workspaces#AgenticConnectorErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.agentic_connector_error

AgenticConnectorErrorList: TypeAlias = list[
    "capo_workspaces.types.agentic_connector_error.AgenticConnectorError"
]


# --- awsJson1_1 ser/de ---
def deserialize_aws_json_1_1(data: list) -> AgenticConnectorErrorList:
    import capo_workspaces.types.agentic_connector_error

    out: AgenticConnectorErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workspaces.types.agentic_connector_error.deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def deserialize_cbor(data: list) -> AgenticConnectorErrorList:
    import capo_workspaces.types.agentic_connector_error

    out: AgenticConnectorErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_workspaces.types.agentic_connector_error.deserialize_cbor(item))
    return out
