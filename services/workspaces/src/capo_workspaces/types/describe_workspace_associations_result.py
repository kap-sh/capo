"""Generated from Smithy shape ``com.amazonaws.workspaces#DescribeWorkspaceAssociationsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.workspace_resource_association_list


class DescribeWorkspaceAssociationsResult(TypedDict, closed=True):
    associations: NotRequired[
        "capo_workspaces.types.workspace_resource_association_list.WorkspaceResourceAssociationList"
    ]
    """<p>List of information about the specified associations.</p>"""


# --- awsJson1_1 ser/de ---
def deserialize_aws_json_1_1(data: dict) -> DescribeWorkspaceAssociationsResult:
    out: DescribeWorkspaceAssociationsResult = {}  # type: ignore[typeddict-item]
    if data.get("Associations") is not None:
        import capo_workspaces.types.workspace_resource_association_list

        out["associations"] = (
            capo_workspaces.types.workspace_resource_association_list.deserialize_aws_json_1_1(
                data["Associations"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def deserialize_cbor(data: dict) -> DescribeWorkspaceAssociationsResult:
    out: DescribeWorkspaceAssociationsResult = {}  # type: ignore[typeddict-item]
    if data.get("Associations") is not None:
        import capo_workspaces.types.workspace_resource_association_list

        out["associations"] = (
            capo_workspaces.types.workspace_resource_association_list.deserialize_cbor(
                data["Associations"]
            )
        )
    return out
