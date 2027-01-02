"""Generated from Smithy shape ``com.amazonaws.devicefarm#ListTestGridProjectsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_device_farm.types.pagination_token
    import capo_device_farm.types.test_grid_projects


class ListTestGridProjectsResult(TypedDict, closed=True):
    test_grid_projects: NotRequired[
        "capo_device_farm.types.test_grid_projects.TestGridProjects"
    ]
    """<p>The list of TestGridProjects, based on a <a>ListTestGridProjectsRequest</a>.</p>"""
    next_token: NotRequired["capo_device_farm.types.pagination_token.PaginationToken"]
    """<p>Used for pagination. Pass into <a>ListTestGridProjects</a> to get more results in a paginated request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListTestGridProjectsResult:
    out: ListTestGridProjectsResult = {}  # type: ignore[typeddict-item]
    if data.get("testGridProjects") is not None:
        import capo_device_farm.types.test_grid_projects

        out["test_grid_projects"] = (
            capo_device_farm.types.test_grid_projects._deserialize_aws_json_1_1(
                data["testGridProjects"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
