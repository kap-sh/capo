"""Generated from Smithy shape ``com.amazonaws.opensearchserverless#ListAccessPoliciesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearchserverless.types.access_policy_summaries


class ListAccessPoliciesResponse(TypedDict, closed=True):
    access_policy_summaries: NotRequired[
        "capo_opensearchserverless.types.access_policy_summaries.AccessPolicySummaries"
    ]
    """<p>Details about the requested access policies.</p>"""
    next_token: NotRequired["str"]
    """<p>When <code>nextToken</code> is returned, there are more results available. The value of <code>nextToken</code> is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListAccessPoliciesResponse:
    out: ListAccessPoliciesResponse = {}  # type: ignore[typeddict-item]
    if data.get("accessPolicySummaries") is not None:
        import capo_opensearchserverless.types.access_policy_summaries

        out["access_policy_summaries"] = (
            capo_opensearchserverless.types.access_policy_summaries._deserialize_aws_json_1_0(
                data["accessPolicySummaries"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
