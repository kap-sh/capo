"""Generated from Smithy shape ``com.amazonaws.workspaces#BatchGetWorkspaceEnforcedPolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.workspace_enforced_policy_lookup_id_list


class BatchGetWorkspaceEnforcedPolicyRequest(TypedDict, closed=True):
    policy_ids: "capo_workspaces.types.workspace_enforced_policy_lookup_id_list.WorkspaceEnforcedPolicyLookupIdList"
    """<p>The identifiers of the policies to describe. If you specify an identifier more than once, the response includes it only once.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: BatchGetWorkspaceEnforcedPolicyRequest) -> dict:
    out: dict = {}
    import capo_workspaces.types.workspace_enforced_policy_lookup_id_list

    out["PolicyIds"] = (
        capo_workspaces.types.workspace_enforced_policy_lookup_id_list._serialize_aws_json_1_1(
            value["policy_ids"]
        )
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: BatchGetWorkspaceEnforcedPolicyRequest) -> dict:
    out: dict = {}
    import capo_workspaces.types.workspace_enforced_policy_lookup_id_list

    out["PolicyIds"] = (
        capo_workspaces.types.workspace_enforced_policy_lookup_id_list._serialize_cbor(
            value["policy_ids"]
        )
    )
    return out
