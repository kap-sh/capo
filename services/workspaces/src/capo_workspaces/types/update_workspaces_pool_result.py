"""Generated from Smithy shape ``com.amazonaws.workspaces#UpdateWorkspacesPoolResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.workspaces_pool


class UpdateWorkspacesPoolResult(TypedDict, closed=True):
    workspaces_pool: NotRequired["capo_workspaces.types.workspaces_pool.WorkspacesPool"]
    """<p>Describes the specified pool.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateWorkspacesPoolResult:
    out: UpdateWorkspacesPoolResult = {}  # type: ignore[typeddict-item]
    if data.get("WorkspacesPool") is not None:
        import capo_workspaces.types.workspaces_pool

        out["workspaces_pool"] = (
            capo_workspaces.types.workspaces_pool._deserialize_aws_json_1_1(
                data["WorkspacesPool"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> UpdateWorkspacesPoolResult:
    out: UpdateWorkspacesPoolResult = {}  # type: ignore[typeddict-item]
    if data.get("WorkspacesPool") is not None:
        import capo_workspaces.types.workspaces_pool

        out["workspaces_pool"] = (
            capo_workspaces.types.workspaces_pool._deserialize_cbor(
                data["WorkspacesPool"]
            )
        )
    return out
