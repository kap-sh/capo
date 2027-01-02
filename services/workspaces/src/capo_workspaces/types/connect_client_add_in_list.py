"""Generated from Smithy shape ``com.amazonaws.workspaces#ConnectClientAddInList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.connect_client_add_in

ConnectClientAddInList: TypeAlias = list[
    "capo_workspaces.types.connect_client_add_in.ConnectClientAddIn"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ConnectClientAddInList:
    import capo_workspaces.types.connect_client_add_in

    out: ConnectClientAddInList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workspaces.types.connect_client_add_in._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ConnectClientAddInList:
    import capo_workspaces.types.connect_client_add_in

    out: ConnectClientAddInList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_workspaces.types.connect_client_add_in._deserialize_cbor(item))
    return out
