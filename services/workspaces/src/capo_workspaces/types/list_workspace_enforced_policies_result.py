"""Generated from Smithy shape ``com.amazonaws.workspaces#ListWorkspaceEnforcedPoliciesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.pagination_token
    import capo_workspaces.types.workspace_enforced_policy_list_summary_page


class ListWorkspaceEnforcedPoliciesResult(TypedDict, closed=True):
    policy_summaries: "capo_workspaces.types.workspace_enforced_policy_list_summary_page.WorkspaceEnforcedPolicyListSummaryPage"
    """<p>The policy summaries.</p>"""
    next_token: NotRequired["capo_workspaces.types.pagination_token.PaginationToken"]
    """<p>The token to use to retrieve the next page of results, or null if there are no more results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListWorkspaceEnforcedPoliciesResult:
    out: ListWorkspaceEnforcedPoliciesResult = {}  # type: ignore[typeddict-item]
    if data.get("PolicySummaries") is not None:
        import capo_workspaces.types.workspace_enforced_policy_list_summary_page

        out["policy_summaries"] = (
            capo_workspaces.types.workspace_enforced_policy_list_summary_page._deserialize_aws_json_1_1(
                data["PolicySummaries"]
            )
        )
    else:
        out["policy_summaries"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ListWorkspaceEnforcedPoliciesResult:
    out: ListWorkspaceEnforcedPoliciesResult = {}  # type: ignore[typeddict-item]
    if data.get("PolicySummaries") is not None:
        import capo_workspaces.types.workspace_enforced_policy_list_summary_page

        out["policy_summaries"] = (
            capo_workspaces.types.workspace_enforced_policy_list_summary_page._deserialize_cbor(
                data["PolicySummaries"]
            )
        )
    else:
        out["policy_summaries"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
