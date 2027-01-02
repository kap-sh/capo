"""Generated from Smithy shape ``com.amazonaws.workspaces#CreateStandbyWorkspacesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.region
    import capo_workspaces.types.standby_workspaces_list


class CreateStandbyWorkspacesRequest(TypedDict, closed=True):
    primary_region: "capo_workspaces.types.region.Region"
    """<p>The Region of the primary WorkSpace.</p>"""
    standby_workspaces: (
        "capo_workspaces.types.standby_workspaces_list.StandbyWorkspacesList"
    )
    """<p>Information about the standby WorkSpace to be created.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreateStandbyWorkspacesRequest) -> dict:
    out: dict = {}
    out["PrimaryRegion"] = value["primary_region"]
    import capo_workspaces.types.standby_workspaces_list

    out["StandbyWorkspaces"] = (
        capo_workspaces.types.standby_workspaces_list._serialize_aws_json_1_1(
            value["standby_workspaces"]
        )
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CreateStandbyWorkspacesRequest) -> dict:
    out: dict = {}
    out["PrimaryRegion"] = value["primary_region"]
    import capo_workspaces.types.standby_workspaces_list

    out["StandbyWorkspaces"] = (
        capo_workspaces.types.standby_workspaces_list._serialize_cbor(
            value["standby_workspaces"]
        )
    )
    return out
