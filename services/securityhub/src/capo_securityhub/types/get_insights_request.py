"""Generated from Smithy shape ``com.amazonaws.securityhub#GetInsightsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.arn_list
    import capo_securityhub.types.max_results
    import capo_securityhub.types.next_token


class GetInsightsRequest(TypedDict, closed=True):
    insight_arns: NotRequired["capo_securityhub.types.arn_list.ArnList"]
    """<p>The ARNs of the insights to describe. If you don't provide any insight ARNs, then <code>GetInsights</code> returns all of your custom insights. It does not return any managed insights.</p>"""
    next_token: NotRequired["capo_securityhub.types.next_token.NextToken"]
    """<p>The token that is required for pagination. On your first call to the <code>GetInsights</code> operation, set the value of this parameter to <code>NULL</code>.</p> <p>For subsequent calls to the operation, to continue listing data, set the value of this parameter to the value returned from the previous response.</p>"""
    max_results: NotRequired["capo_securityhub.types.max_results.MaxResults"]
    """<p>The maximum number of items to return in the response.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetInsightsRequest) -> dict:
    out: dict = {}
    if "insight_arns" in value:
        import capo_securityhub.types.arn_list

        out["InsightArns"] = capo_securityhub.types.arn_list._serialize_json(
            value["insight_arns"]
        )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    return out
