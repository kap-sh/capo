"""Generated from Smithy shape ``com.amazonaws.workspaces#CreateWorkspaceBundleResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.workspace_bundle


class CreateWorkspaceBundleResult(TypedDict, closed=True):
    workspace_bundle: NotRequired[
        "capo_workspaces.types.workspace_bundle.WorkspaceBundle"
    ]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateWorkspaceBundleResult:
    out: CreateWorkspaceBundleResult = {}  # type: ignore[typeddict-item]
    if data.get("WorkspaceBundle") is not None:
        import capo_workspaces.types.workspace_bundle

        out["workspace_bundle"] = (
            capo_workspaces.types.workspace_bundle._deserialize_aws_json_1_1(
                data["WorkspaceBundle"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> CreateWorkspaceBundleResult:
    out: CreateWorkspaceBundleResult = {}  # type: ignore[typeddict-item]
    if data.get("WorkspaceBundle") is not None:
        import capo_workspaces.types.workspace_bundle

        out["workspace_bundle"] = (
            capo_workspaces.types.workspace_bundle._deserialize_cbor(
                data["WorkspaceBundle"]
            )
        )
    return out
