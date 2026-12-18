"""Generated from Smithy shape ``com.amazonaws.codecatalyst#ListDevEnvironmentsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecatalyst.types.filters
    import capo_codecatalyst.types.name_string


class ListDevEnvironmentsRequest(TypedDict, closed=True):
    space_name: "capo_codecatalyst.types.name_string.NameString"
    """<p>The name of the space.</p>"""
    project_name: NotRequired["capo_codecatalyst.types.name_string.NameString"]
    """<p>The name of the project in the space.</p>"""
    filters: NotRequired["capo_codecatalyst.types.filters.Filters"]
    """<p>Information about filters to apply to narrow the results returned in the list.</p>"""
    next_token: NotRequired["str"]
    """<p>A token returned from a call to this API to indicate the next batch of results to return, if any.</p>"""
    max_results: NotRequired["int"]
    """<p>The maximum number of results to show in a single call to this API. If the number of results is larger than the number you specified, the response will include a <code>NextToken</code> element, which you can use to obtain additional results.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListDevEnvironmentsRequest) -> dict:
    out: dict = {}
    if "project_name" in value:
        out["projectName"] = value["project_name"]
    if "filters" in value:
        import capo_codecatalyst.types.filters

        out["filters"] = capo_codecatalyst.types.filters.serialize_json(
            value["filters"]
        )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    return out


def deserialize_json(data: dict) -> ListDevEnvironmentsRequest:
    out: ListDevEnvironmentsRequest = {}  # type: ignore[typeddict-item]
    if data.get("spaceName") is not None:
        out["space_name"] = data["spaceName"]
    else:
        out["space_name"] = ""
    if data.get("projectName") is not None:
        out["project_name"] = data["projectName"]
    if data.get("filters") is not None:
        import capo_codecatalyst.types.filters

        out["filters"] = capo_codecatalyst.types.filters.deserialize_json(
            data["filters"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    return out
