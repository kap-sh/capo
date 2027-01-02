"""Generated from Smithy shape ``com.amazonaws.ssm#ListComplianceSummariesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.compliance_string_filter_list
    import capo_ssm.types.max_results
    import capo_ssm.types.next_token


class ListComplianceSummariesRequest(TypedDict, closed=True):
    filters: NotRequired[
        "capo_ssm.types.compliance_string_filter_list.ComplianceStringFilterList"
    ]
    """<p>One or more compliance or inventory filters. Use a filter to return a more specific list of results.</p>"""
    next_token: NotRequired["capo_ssm.types.next_token.NextToken"]
    """<p>A token to start the list. Use this token to get the next set of results. </p>"""
    max_results: NotRequired["capo_ssm.types.max_results.MaxResults"]
    """<p>The maximum number of items to return for this call. Currently, you can specify null or 50. The call also returns a token that you can specify in a subsequent call to get the next set of results.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListComplianceSummariesRequest) -> dict:
    out: dict = {}
    if "filters" in value:
        import capo_ssm.types.compliance_string_filter_list

        out["Filters"] = (
            capo_ssm.types.compliance_string_filter_list._serialize_aws_json_1_1(
                value["filters"]
            )
        )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    return out
