"""Generated from Smithy shape ``com.amazonaws.amplifyuibuilder#ListCodegenJobsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifyuibuilder.types.app_id
    import capo_amplifyuibuilder.types.list_codegen_jobs_limit


class ListCodegenJobsRequest(TypedDict, closed=True):
    app_id: "capo_amplifyuibuilder.types.app_id.AppId"
    """<p>The unique ID for the Amplify app.</p>"""
    environment_name: "str"
    """<p>The name of the backend environment that is a part of the Amplify app.</p>"""
    next_token: NotRequired["str"]
    """<p>The token to request the next page of results.</p>"""
    max_results: NotRequired[
        "capo_amplifyuibuilder.types.list_codegen_jobs_limit.ListCodegenJobsLimit"
    ]
    """<p>The maximum number of jobs to retrieve.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListCodegenJobsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListCodegenJobsRequest:
    out: ListCodegenJobsRequest = {}  # type: ignore[typeddict-item]
    if data.get("appId") is not None:
        out["app_id"] = data["appId"]
    else:
        out["app_id"] = ""
    if data.get("environmentName") is not None:
        out["environment_name"] = data["environmentName"]
    else:
        out["environment_name"] = ""
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    return out
