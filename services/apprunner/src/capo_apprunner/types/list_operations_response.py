"""Generated from Smithy shape ``com.amazonaws.apprunner#ListOperationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apprunner.types.operation_summary_list
    import capo_apprunner.types.string


class ListOperationsResponse(TypedDict, closed=True):
    operation_summary_list: NotRequired[
        "capo_apprunner.types.operation_summary_list.OperationSummaryList"
    ]
    """<p>A list of operation summary information records. In a paginated request, the request returns up to <code>MaxResults</code> records for each call.</p>"""
    next_token: NotRequired["capo_apprunner.types.string.String"]
    """<p>The token that you can pass in a subsequent request to get the next result page. It's returned in a paginated request.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListOperationsResponse:
    out: ListOperationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("OperationSummaryList") is not None:
        import capo_apprunner.types.operation_summary_list

        out["operation_summary_list"] = (
            capo_apprunner.types.operation_summary_list._deserialize_aws_json_1_0(
                data["OperationSummaryList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
