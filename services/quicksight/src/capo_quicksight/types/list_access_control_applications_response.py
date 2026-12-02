"""Generated from Smithy shape ``com.amazonaws.quicksight#ListAccessControlApplicationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.access_control_application_summary_list
    import capo_quicksight.types.status_code2


class ListAccessControlApplicationsResponse(TypedDict, closed=True):
    status: "capo_quicksight.types.status_code2.StatusCode2"
    """<p>The HTTP status of the request.</p>"""
    request_id: "str"
    """<p>The Amazon Web Services request ID for this operation.</p>"""
    access_control_applications: "capo_quicksight.types.access_control_application_summary_list.AccessControlApplicationSummaryList"
    """<p>A list of access control application summaries.</p>"""
    next_token: NotRequired["str"]
    """<p>The token for the next set of results, or null if there are no more results.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListAccessControlApplicationsResponse) -> dict:
    out: dict = {}
    out["RequestId"] = value["request_id"]
    import capo_quicksight.types.access_control_application_summary_list

    out["AccessControlApplications"] = (
        capo_quicksight.types.access_control_application_summary_list.serialize_json(
            value["access_control_applications"]
        )
    )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> ListAccessControlApplicationsResponse:
    out: ListAccessControlApplicationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    else:
        out["request_id"] = ""
    if data.get("AccessControlApplications") is not None:
        import capo_quicksight.types.access_control_application_summary_list

        out["access_control_applications"] = (
            capo_quicksight.types.access_control_application_summary_list.deserialize_json(
                data["AccessControlApplications"]
            )
        )
    else:
        out["access_control_applications"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
