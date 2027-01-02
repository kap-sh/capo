"""Generated from Smithy shape ``com.amazonaws.workspaces#RelatedWorkspaceProperties``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.region
    import capo_workspaces.types.standby_workspace_relationship_type
    import capo_workspaces.types.workspace_id
    import capo_workspaces.types.workspace_state


class RelatedWorkspaceProperties(TypedDict, closed=True):
    workspace_id: NotRequired["capo_workspaces.types.workspace_id.WorkspaceId"]
    """<p>The identifier of the related WorkSpace.</p>"""
    region: NotRequired["capo_workspaces.types.region.Region"]
    """<p>The Region of the related WorkSpace.</p>"""
    state: NotRequired["capo_workspaces.types.workspace_state.WorkspaceState"]
    """<p>Indicates the state of the WorkSpace.</p>"""
    type: NotRequired[
        "capo_workspaces.types.standby_workspace_relationship_type.StandbyWorkspaceRelationshipType"
    ]
    """<p>Indicates the type of WorkSpace.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> RelatedWorkspaceProperties:
    out: RelatedWorkspaceProperties = {}  # type: ignore[typeddict-item]
    if data.get("WorkspaceId") is not None:
        out["workspace_id"] = data["WorkspaceId"]
    if data.get("Region") is not None:
        out["region"] = data["Region"]
    if data.get("State") is not None:
        import capo_workspaces.types.workspace_state

        out["state"] = capo_workspaces.types.workspace_state._deserialize_aws_json_1_1(
            data["State"]
        )
    if data.get("Type") is not None:
        import capo_workspaces.types.standby_workspace_relationship_type

        out["type"] = (
            capo_workspaces.types.standby_workspace_relationship_type._deserialize_aws_json_1_1(
                data["Type"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> RelatedWorkspaceProperties:
    out: RelatedWorkspaceProperties = {}  # type: ignore[typeddict-item]
    if data.get("WorkspaceId") is not None:
        out["workspace_id"] = data["WorkspaceId"]
    if data.get("Region") is not None:
        out["region"] = data["Region"]
    if data.get("State") is not None:
        import capo_workspaces.types.workspace_state

        out["state"] = capo_workspaces.types.workspace_state._deserialize_cbor(
            data["State"]
        )
    if data.get("Type") is not None:
        import capo_workspaces.types.standby_workspace_relationship_type

        out["type"] = (
            capo_workspaces.types.standby_workspace_relationship_type._deserialize_cbor(
                data["Type"]
            )
        )
    return out
