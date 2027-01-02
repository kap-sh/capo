"""Generated from Smithy shape ``com.amazonaws.workspaces#DisassociateWorkspaceApplicationResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.workspace_resource_association


class DisassociateWorkspaceApplicationResult(TypedDict, closed=True):
    association: NotRequired[
        "capo_workspaces.types.workspace_resource_association.WorkspaceResourceAssociation"
    ]
    """<p>Information about the targeted association.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DisassociateWorkspaceApplicationResult:
    out: DisassociateWorkspaceApplicationResult = {}  # type: ignore[typeddict-item]
    if data.get("Association") is not None:
        import capo_workspaces.types.workspace_resource_association

        out["association"] = (
            capo_workspaces.types.workspace_resource_association._deserialize_aws_json_1_1(
                data["Association"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DisassociateWorkspaceApplicationResult:
    out: DisassociateWorkspaceApplicationResult = {}  # type: ignore[typeddict-item]
    if data.get("Association") is not None:
        import capo_workspaces.types.workspace_resource_association

        out["association"] = (
            capo_workspaces.types.workspace_resource_association._deserialize_cbor(
                data["Association"]
            )
        )
    return out
