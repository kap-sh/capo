"""Generated from Smithy shape ``com.amazonaws.iot#ListCommandExecutionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.command_execution_summary_list
    import capo_iot.types.next_token


class ListCommandExecutionsResponse(TypedDict, closed=True):
    command_executions: NotRequired[
        "capo_iot.types.command_execution_summary_list.CommandExecutionSummaryList"
    ]
    """<p>The list of command executions.</p>"""
    next_token: NotRequired["capo_iot.types.next_token.NextToken"]
    """<p>The token to use to get the next set of results, or <code>null</code> if there are no additional results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListCommandExecutionsResponse:
    out: ListCommandExecutionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("commandExecutions") is not None:
        import capo_iot.types.command_execution_summary_list

        out["command_executions"] = (
            capo_iot.types.command_execution_summary_list._deserialize_json(
                data["commandExecutions"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
