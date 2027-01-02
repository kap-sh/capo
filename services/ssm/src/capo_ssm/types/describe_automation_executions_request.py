"""Generated from Smithy shape ``com.amazonaws.ssm#DescribeAutomationExecutionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.automation_execution_filter_list
    import capo_ssm.types.max_results
    import capo_ssm.types.next_token


class DescribeAutomationExecutionsRequest(TypedDict, closed=True):
    filters: NotRequired[
        "capo_ssm.types.automation_execution_filter_list.AutomationExecutionFilterList"
    ]
    """<p>Filters used to limit the scope of executions that are requested.</p>"""
    max_results: NotRequired["capo_ssm.types.max_results.MaxResults"]
    """<p>The maximum number of items to return for this call. The call also returns a token that you can specify in a subsequent call to get the next set of results.</p>"""
    next_token: NotRequired["capo_ssm.types.next_token.NextToken"]
    """<p>The token for the next set of items to return. (You received this token from a previous call.)</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeAutomationExecutionsRequest) -> dict:
    out: dict = {}
    if "filters" in value:
        import capo_ssm.types.automation_execution_filter_list

        out["Filters"] = (
            capo_ssm.types.automation_execution_filter_list._serialize_aws_json_1_1(
                value["filters"]
            )
        )
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out
