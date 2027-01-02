"""Generated from Smithy shape ``com.amazonaws.devicefarm#ListTestGridSessionActionsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_device_farm.types.pagination_token
    import capo_device_farm.types.test_grid_session_actions


class ListTestGridSessionActionsResult(TypedDict, closed=True):
    actions: NotRequired[
        "capo_device_farm.types.test_grid_session_actions.TestGridSessionActions"
    ]
    """<p>The action taken by the session.</p>"""
    next_token: NotRequired["capo_device_farm.types.pagination_token.PaginationToken"]
    """<p>Pagination token.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListTestGridSessionActionsResult:
    out: ListTestGridSessionActionsResult = {}  # type: ignore[typeddict-item]
    if data.get("actions") is not None:
        import capo_device_farm.types.test_grid_session_actions

        out["actions"] = (
            capo_device_farm.types.test_grid_session_actions._deserialize_aws_json_1_1(
                data["actions"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
