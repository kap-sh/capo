"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#ListPoliciesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.next_token
    import capo_resiliencehubv2.types.policy_summary_list


class ListPoliciesResponse(TypedDict, closed=True):
    policy_summaries: "capo_resiliencehubv2.types.policy_summary_list.PolicySummaryList"
    """<p>The list of policy summaries.</p>"""
    next_token: NotRequired["capo_resiliencehubv2.types.next_token.NextToken"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListPoliciesResponse:
    out: ListPoliciesResponse = {}  # type: ignore[typeddict-item]
    if data.get("policySummaries") is not None:
        import capo_resiliencehubv2.types.policy_summary_list

        out["policy_summaries"] = (
            capo_resiliencehubv2.types.policy_summary_list._deserialize_json(
                data["policySummaries"]
            )
        )
    else:
        out["policy_summaries"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
