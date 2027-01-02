"""Generated from Smithy shape ``com.amazonaws.iot#ListAuditMitigationActionsExecutionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.audit_mitigation_action_execution_metadata_list
    import capo_iot.types.next_token


class ListAuditMitigationActionsExecutionsResponse(TypedDict, closed=True):
    actions_executions: NotRequired[
        "capo_iot.types.audit_mitigation_action_execution_metadata_list.AuditMitigationActionExecutionMetadataList"
    ]
    """<p>A set of task execution results based on the input parameters. Details include the mitigation action applied, start time, and task status.</p>"""
    next_token: NotRequired["capo_iot.types.next_token.NextToken"]
    """<p>The token for the next set of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListAuditMitigationActionsExecutionsResponse:
    out: ListAuditMitigationActionsExecutionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("actionsExecutions") is not None:
        import capo_iot.types.audit_mitigation_action_execution_metadata_list

        out["actions_executions"] = (
            capo_iot.types.audit_mitigation_action_execution_metadata_list._deserialize_json(
                data["actionsExecutions"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
