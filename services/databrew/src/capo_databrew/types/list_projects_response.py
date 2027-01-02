"""Generated from Smithy shape ``com.amazonaws.databrew#ListProjectsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_databrew.types.next_token
    import capo_databrew.types.project_list


class ListProjectsResponse(TypedDict, closed=True):
    projects: "capo_databrew.types.project_list.ProjectList"
    """<p>A list of projects that are defined .</p>"""
    next_token: NotRequired["capo_databrew.types.next_token.NextToken"]
    """<p>A token that you can use in a subsequent call to retrieve the next set of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListProjectsResponse:
    out: ListProjectsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Projects") is not None:
        import capo_databrew.types.project_list

        out["projects"] = capo_databrew.types.project_list._deserialize_json(
            data["Projects"]
        )
    else:
        out["projects"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
