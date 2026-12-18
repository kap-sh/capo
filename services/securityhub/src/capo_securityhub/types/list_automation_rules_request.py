"""Generated from Smithy shape ``com.amazonaws.securityhub#ListAutomationRulesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.max_results
    import capo_securityhub.types.next_token


class ListAutomationRulesRequest(TypedDict, closed=True):
    next_token: NotRequired["capo_securityhub.types.next_token.NextToken"]
    """<p> A token to specify where to start paginating the response. This is the <code>NextToken</code> from a previously truncated response. On your first call to the <code>ListAutomationRules</code> API, set the value of this parameter to <code>NULL</code>. </p>"""
    max_results: NotRequired["capo_securityhub.types.max_results.MaxResults"]
    """<p> The maximum number of rules to return in the response. This currently ranges from 1 to 100. </p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListAutomationRulesRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListAutomationRulesRequest:
    out: ListAutomationRulesRequest = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    return out
