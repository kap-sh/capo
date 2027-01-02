"""Generated from Smithy shape ``com.amazonaws.workspaces#AssociateWorkspaceApplicationResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.workspace_resource_association


class AssociateWorkspaceApplicationResult(TypedDict, closed=True):
    association: NotRequired[
        "capo_workspaces.types.workspace_resource_association.WorkspaceResourceAssociation"
    ]
    """<p>Information about the association between the specified WorkSpace and the specified application.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AssociateWorkspaceApplicationResult:
    out: AssociateWorkspaceApplicationResult = {}  # type: ignore[typeddict-item]
    if data.get("Association") is not None:
        import capo_workspaces.types.workspace_resource_association

        out["association"] = (
            capo_workspaces.types.workspace_resource_association._deserialize_aws_json_1_1(
                data["Association"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> AssociateWorkspaceApplicationResult:
    out: AssociateWorkspaceApplicationResult = {}  # type: ignore[typeddict-item]
    if data.get("Association") is not None:
        import capo_workspaces.types.workspace_resource_association

        out["association"] = (
            capo_workspaces.types.workspace_resource_association._deserialize_cbor(
                data["Association"]
            )
        )
    return out
