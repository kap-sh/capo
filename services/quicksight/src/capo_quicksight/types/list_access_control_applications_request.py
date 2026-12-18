"""Generated from Smithy shape ``com.amazonaws.quicksight#ListAccessControlApplicationsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.aws_account_id
    import capo_quicksight.types.list_access_control_applications_request_max_results_integer
    import capo_quicksight.types.namespace


class ListAccessControlApplicationsRequest(TypedDict, closed=True):
    aws_account_id: "capo_quicksight.types.aws_account_id.AwsAccountId"
    """<p>The ID of the Amazon Web Services account that contains the Quick Sight account.</p>"""
    namespace: NotRequired["capo_quicksight.types.namespace.Namespace"]
    """<p>The namespace to filter by. If you don't specify a namespace, access control applications in all namespaces are returned.</p>"""
    max_results: NotRequired[
        "capo_quicksight.types.list_access_control_applications_request_max_results_integer.ListAccessControlApplicationsRequestMaxResultsInteger"
    ]
    """<p>The maximum number of results to return. The default is 100.</p>"""
    next_token: NotRequired["str"]
    """<p>The token for the next set of results, or null if there are no more results.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListAccessControlApplicationsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListAccessControlApplicationsRequest:
    out: ListAccessControlApplicationsRequest = {}  # type: ignore[typeddict-item]
    if data.get("AwsAccountId") is not None:
        out["aws_account_id"] = data["AwsAccountId"]
    else:
        out["aws_account_id"] = ""
    if data.get("Namespace") is not None:
        out["namespace"] = data["Namespace"]
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
