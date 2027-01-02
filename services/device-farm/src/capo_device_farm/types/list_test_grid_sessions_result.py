"""Generated from Smithy shape ``com.amazonaws.devicefarm#ListTestGridSessionsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_device_farm.types.pagination_token
    import capo_device_farm.types.test_grid_sessions


class ListTestGridSessionsResult(TypedDict, closed=True):
    test_grid_sessions: NotRequired[
        "capo_device_farm.types.test_grid_sessions.TestGridSessions"
    ]
    """<p>The sessions that match the criteria in a <a>ListTestGridSessionsRequest</a>. </p>"""
    next_token: NotRequired["capo_device_farm.types.pagination_token.PaginationToken"]
    """<p>Pagination token.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListTestGridSessionsResult:
    out: ListTestGridSessionsResult = {}  # type: ignore[typeddict-item]
    if data.get("testGridSessions") is not None:
        import capo_device_farm.types.test_grid_sessions

        out["test_grid_sessions"] = (
            capo_device_farm.types.test_grid_sessions._deserialize_aws_json_1_1(
                data["testGridSessions"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
