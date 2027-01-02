"""Generated from Smithy shape ``com.amazonaws.workspaces#TerminateWorkspacesPoolRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.workspaces_pool_id


class TerminateWorkspacesPoolRequest(TypedDict, closed=True):
    pool_id: "capo_workspaces.types.workspaces_pool_id.WorkspacesPoolId"
    """<p>The identifier of the pool.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TerminateWorkspacesPoolRequest) -> dict:
    out: dict = {}
    out["PoolId"] = value["pool_id"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TerminateWorkspacesPoolRequest) -> dict:
    out: dict = {}
    out["PoolId"] = value["pool_id"]
    return out
