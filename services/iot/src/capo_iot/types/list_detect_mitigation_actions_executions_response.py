"""Generated from Smithy shape ``com.amazonaws.iot#ListDetectMitigationActionsExecutionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.detect_mitigation_action_execution_list
    import capo_iot.types.next_token


class ListDetectMitigationActionsExecutionsResponse(TypedDict, closed=True):
    actions_executions: NotRequired[
        "capo_iot.types.detect_mitigation_action_execution_list.DetectMitigationActionExecutionList"
    ]
    """<p> List of actions executions. </p>"""
    next_token: NotRequired["capo_iot.types.next_token.NextToken"]
    """<p> A token that can be used to retrieve the next set of results, or <code>null</code> if there are no additional results. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListDetectMitigationActionsExecutionsResponse:
    out: ListDetectMitigationActionsExecutionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("actionsExecutions") is not None:
        import capo_iot.types.detect_mitigation_action_execution_list

        out["actions_executions"] = (
            capo_iot.types.detect_mitigation_action_execution_list._deserialize_json(
                data["actionsExecutions"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
