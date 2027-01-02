"""Generated from Smithy shape ``com.amazonaws.imagebuilder#ListLifecyclePoliciesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.lifecycle_policy_summary_list
    import capo_imagebuilder.types.pagination_token


class ListLifecyclePoliciesResponse(TypedDict, closed=True):
    lifecycle_policy_summary_list: NotRequired[
        "capo_imagebuilder.types.lifecycle_policy_summary_list.LifecyclePolicySummaryList"
    ]
    """<p>A list of lifecycle policies in your Amazon Web Services account that meet the criteria specified in the request.</p>"""
    next_token: NotRequired["capo_imagebuilder.types.pagination_token.PaginationToken"]
    """<p>The next token used for paginated responses. When this field isn't empty, there are additional elements that the service hasn't included in this request. Use this token with the next request to retrieve additional objects.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListLifecyclePoliciesResponse:
    out: ListLifecyclePoliciesResponse = {}  # type: ignore[typeddict-item]
    if data.get("lifecyclePolicySummaryList") is not None:
        import capo_imagebuilder.types.lifecycle_policy_summary_list

        out["lifecycle_policy_summary_list"] = (
            capo_imagebuilder.types.lifecycle_policy_summary_list._deserialize_json(
                data["lifecyclePolicySummaryList"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
