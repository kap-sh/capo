"""Generated from Smithy shape ``com.amazonaws.quicksight#ListOAuthClientApplicationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.o_auth_client_application_summary_list
    import capo_quicksight.types.status_code
    import capo_quicksight.types.string


class ListOAuthClientApplicationsResponse(TypedDict, closed=True):
    o_auth_client_applications: NotRequired[
        "capo_quicksight.types.o_auth_client_application_summary_list.OAuthClientApplicationSummaryList"
    ]
    """<p>A list of OAuthClientApplication summaries.</p>"""
    next_token: NotRequired["capo_quicksight.types.string.String"]
    """<p>A pagination token that can be used in a subsequent request.</p>"""
    request_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""
    status: "capo_quicksight.types.status_code.StatusCode"
    """<p>The HTTP status of the request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListOAuthClientApplicationsResponse:
    out: ListOAuthClientApplicationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("OAuthClientApplications") is not None:
        import capo_quicksight.types.o_auth_client_application_summary_list

        out["o_auth_client_applications"] = (
            capo_quicksight.types.o_auth_client_application_summary_list._deserialize_json(
                data["OAuthClientApplications"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    return out
