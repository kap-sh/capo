"""Generated from Smithy shape ``com.amazonaws.emrserverless#ListSessionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr_serverless.types.application_id
    import capo_emr_serverless.types.date
    import capo_emr_serverless.types.next_token
    import capo_emr_serverless.types.session_state_set


class ListSessionsRequest(TypedDict, closed=True):
    application_id: "capo_emr_serverless.types.application_id.ApplicationId"
    """<p>The ID of the application to list sessions for.</p>"""
    next_token: NotRequired["capo_emr_serverless.types.next_token.NextToken"]
    """<p>The token for the next set of session results.</p>"""
    max_results: NotRequired["int"]
    """<p>The maximum number of sessions to return in each page of results.</p>"""
    states: NotRequired["capo_emr_serverless.types.session_state_set.SessionStateSet"]
    """<p>An optional filter for session states. Note that if this filter contains multiple states, the resulting list will be grouped by the state.</p>"""
    created_at_after: NotRequired["capo_emr_serverless.types.date.Date"]
    """<p>The lower bound of the option to filter by creation date and time.</p>"""
    created_at_before: NotRequired["capo_emr_serverless.types.date.Date"]
    """<p>The upper bound of the option to filter by creation date and time.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListSessionsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListSessionsRequest:
    out: ListSessionsRequest = {}  # type: ignore[typeddict-item]
    if data.get("applicationId") is not None:
        out["application_id"] = data["applicationId"]
    else:
        out["application_id"] = ""
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("states") is not None:
        import capo_emr_serverless.types.session_state_set

        out["states"] = capo_emr_serverless.types.session_state_set.deserialize_json(
            data["states"]
        )
    if data.get("createdAtAfter") is not None:
        import capo_emr_serverless.types.date

        out["created_at_after"] = capo_emr_serverless.types.date.deserialize_json(
            data["createdAtAfter"]
        )
    if data.get("createdAtBefore") is not None:
        import capo_emr_serverless.types.date

        out["created_at_before"] = capo_emr_serverless.types.date.deserialize_json(
            data["createdAtBefore"]
        )
    return out
