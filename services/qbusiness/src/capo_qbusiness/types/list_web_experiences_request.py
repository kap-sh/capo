"""Generated from Smithy shape ``com.amazonaws.qbusiness#ListWebExperiencesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.application_id
    import capo_qbusiness.types.max_results_integer_for_list_web_experiences_request
    import capo_qbusiness.types.next_token


class ListWebExperiencesRequest(TypedDict, closed=True):
    application_id: "capo_qbusiness.types.application_id.ApplicationId"
    """<p>The identifier of the Amazon Q Business application linked to the listed web experiences.</p>"""
    next_token: NotRequired["capo_qbusiness.types.next_token.NextToken"]
    """<p>If the <code>maxResults</code> response was incomplete because there is more data to retrieve, Amazon Q Business returns a pagination token in the response. You can use this pagination token to retrieve the next set of Amazon Q Business conversations.</p>"""
    max_results: NotRequired[
        "capo_qbusiness.types.max_results_integer_for_list_web_experiences_request.MaxResultsIntegerForListWebExperiencesRequest"
    ]
    """<p>The maximum number of Amazon Q Business Web Experiences to return.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListWebExperiencesRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListWebExperiencesRequest:
    out: ListWebExperiencesRequest = {}  # type: ignore[typeddict-item]
    if data.get("applicationId") is not None:
        out["application_id"] = data["applicationId"]
    else:
        out["application_id"] = ""
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    return out
