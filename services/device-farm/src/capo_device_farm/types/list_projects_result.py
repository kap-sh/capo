"""Generated from Smithy shape ``com.amazonaws.devicefarm#ListProjectsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_device_farm.types.pagination_token
    import capo_device_farm.types.projects


class ListProjectsResult(TypedDict, closed=True):
    projects: NotRequired["capo_device_farm.types.projects.Projects"]
    """<p>Information about the projects.</p>"""
    next_token: NotRequired["capo_device_farm.types.pagination_token.PaginationToken"]
    """<p>If the number of items that are returned is significantly large, this is an identifier that is also returned. It can be used in a subsequent call to this operation to return the next set of items in the list.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListProjectsResult:
    out: ListProjectsResult = {}  # type: ignore[typeddict-item]
    if data.get("projects") is not None:
        import capo_device_farm.types.projects

        out["projects"] = capo_device_farm.types.projects._deserialize_aws_json_1_1(
            data["projects"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
