"""Generated from Smithy shape ``com.amazonaws.iot#ListThingRegistrationTasksResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.next_token
    import capo_iot.types.task_id_list


class ListThingRegistrationTasksResponse(TypedDict, closed=True):
    task_ids: NotRequired["capo_iot.types.task_id_list.TaskIdList"]
    """<p>A list of bulk thing provisioning task IDs.</p>"""
    next_token: NotRequired["capo_iot.types.next_token.NextToken"]
    """<p>The token to use to get the next set of results, or <b>null</b> if there are no additional results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListThingRegistrationTasksResponse:
    out: ListThingRegistrationTasksResponse = {}  # type: ignore[typeddict-item]
    if data.get("taskIds") is not None:
        import capo_iot.types.task_id_list

        out["task_ids"] = capo_iot.types.task_id_list._deserialize_json(data["taskIds"])
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
