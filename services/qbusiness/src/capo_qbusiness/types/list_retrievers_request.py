"""Generated from Smithy shape ``com.amazonaws.qbusiness#ListRetrieversRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.application_id
    import capo_qbusiness.types.max_results_integer_for_list_retrievers_request
    import capo_qbusiness.types.next_token


class ListRetrieversRequest(TypedDict, closed=True):
    application_id: "capo_qbusiness.types.application_id.ApplicationId"
    """<p>The identifier of the Amazon Q Business application using the retriever.</p>"""
    next_token: NotRequired["capo_qbusiness.types.next_token.NextToken"]
    """<p>If the number of retrievers returned exceeds <code>maxResults</code>, Amazon Q Business returns a next token as a pagination token to retrieve the next set of retrievers.</p>"""
    max_results: NotRequired[
        "capo_qbusiness.types.max_results_integer_for_list_retrievers_request.MaxResultsIntegerForListRetrieversRequest"
    ]
    """<p>The maximum number of retrievers returned.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListRetrieversRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListRetrieversRequest:
    out: ListRetrieversRequest = {}  # type: ignore[typeddict-item]
    if data.get("applicationId") is not None:
        out["application_id"] = data["applicationId"]
    else:
        out["application_id"] = ""
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    return out
