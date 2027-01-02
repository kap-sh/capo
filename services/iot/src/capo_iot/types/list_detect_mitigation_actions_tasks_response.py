"""Generated from Smithy shape ``com.amazonaws.iot#ListDetectMitigationActionsTasksResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.detect_mitigation_actions_task_summary_list
    import capo_iot.types.next_token


class ListDetectMitigationActionsTasksResponse(TypedDict, closed=True):
    tasks: NotRequired[
        "capo_iot.types.detect_mitigation_actions_task_summary_list.DetectMitigationActionsTaskSummaryList"
    ]
    """<p> The collection of ML Detect mitigation tasks that matched the filter criteria. </p>"""
    next_token: NotRequired["capo_iot.types.next_token.NextToken"]
    """<p> A token that can be used to retrieve the next set of results, or <code>null</code> if there are no additional results. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListDetectMitigationActionsTasksResponse:
    out: ListDetectMitigationActionsTasksResponse = {}  # type: ignore[typeddict-item]
    if data.get("tasks") is not None:
        import capo_iot.types.detect_mitigation_actions_task_summary_list

        out["tasks"] = (
            capo_iot.types.detect_mitigation_actions_task_summary_list._deserialize_json(
                data["tasks"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
