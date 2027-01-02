"""Generated from Smithy shape ``com.amazonaws.opensearchserverless#ListLifecyclePoliciesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearchserverless.types.lifecycle_policy_summaries


class ListLifecyclePoliciesResponse(TypedDict, closed=True):
    lifecycle_policy_summaries: NotRequired[
        "capo_opensearchserverless.types.lifecycle_policy_summaries.LifecyclePolicySummaries"
    ]
    """<p>Details about the requested lifecycle policies.</p>"""
    next_token: NotRequired["str"]
    """<p>When <code>nextToken</code> is returned, there are more results available. The value of <code>nextToken</code> is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListLifecyclePoliciesResponse:
    out: ListLifecyclePoliciesResponse = {}  # type: ignore[typeddict-item]
    if data.get("lifecyclePolicySummaries") is not None:
        import capo_opensearchserverless.types.lifecycle_policy_summaries

        out["lifecycle_policy_summaries"] = (
            capo_opensearchserverless.types.lifecycle_policy_summaries._deserialize_aws_json_1_0(
                data["lifecyclePolicySummaries"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
