"""Generated from Smithy shape ``com.amazonaws.workspaces#StandbyWorkspacesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.standby_workspace

StandbyWorkspacesList: TypeAlias = list[
    "capo_workspaces.types.standby_workspace.StandbyWorkspace"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StandbyWorkspacesList) -> list:
    import capo_workspaces.types.standby_workspace

    out: list = []
    for item in value:
        out.append(
            capo_workspaces.types.standby_workspace._serialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: StandbyWorkspacesList) -> list:
    import capo_workspaces.types.standby_workspace

    out: list = []
    for item in value:
        out.append(capo_workspaces.types.standby_workspace._serialize_cbor(item))
    return out
