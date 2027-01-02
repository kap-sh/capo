"""Generated from Smithy shape ``com.amazonaws.securityhub#DescribeActionTargetsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.arn_list
    import capo_securityhub.types.max_results
    import capo_securityhub.types.next_token


class DescribeActionTargetsRequest(TypedDict, closed=True):
    action_target_arns: NotRequired["capo_securityhub.types.arn_list.ArnList"]
    """<p>A list of custom action target ARNs for the custom action targets to retrieve.</p>"""
    next_token: NotRequired["capo_securityhub.types.next_token.NextToken"]
    """<p>The token that is required for pagination. On your first call to the <code>DescribeActionTargets</code> operation, set the value of this parameter to <code>NULL</code>.</p> <p>For subsequent calls to the operation, to continue listing data, set the value of this parameter to the value returned from the previous response.</p>"""
    max_results: NotRequired["capo_securityhub.types.max_results.MaxResults"]
    """<p>The maximum number of results to return.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeActionTargetsRequest) -> dict:
    out: dict = {}
    if "action_target_arns" in value:
        import capo_securityhub.types.arn_list

        out["ActionTargetArns"] = capo_securityhub.types.arn_list._serialize_json(
            value["action_target_arns"]
        )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    return out
