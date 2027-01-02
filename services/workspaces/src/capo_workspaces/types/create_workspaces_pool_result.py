"""Generated from Smithy shape ``com.amazonaws.workspaces#CreateWorkspacesPoolResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.workspaces_pool


class CreateWorkspacesPoolResult(TypedDict, closed=True):
    workspaces_pool: NotRequired["capo_workspaces.types.workspaces_pool.WorkspacesPool"]
    """<p>Indicates the pool to create.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateWorkspacesPoolResult:
    out: CreateWorkspacesPoolResult = {}  # type: ignore[typeddict-item]
    if data.get("WorkspacesPool") is not None:
        import capo_workspaces.types.workspaces_pool

        out["workspaces_pool"] = (
            capo_workspaces.types.workspaces_pool._deserialize_aws_json_1_1(
                data["WorkspacesPool"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> CreateWorkspacesPoolResult:
    out: CreateWorkspacesPoolResult = {}  # type: ignore[typeddict-item]
    if data.get("WorkspacesPool") is not None:
        import capo_workspaces.types.workspaces_pool

        out["workspaces_pool"] = (
            capo_workspaces.types.workspaces_pool._deserialize_cbor(
                data["WorkspacesPool"]
            )
        )
    return out
