"""Generated from Smithy shape ``com.amazonaws.appflow#DescribeFlowExecutionRecordsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appflow.types.flow_execution_list
    import capo_appflow.types.next_token


class DescribeFlowExecutionRecordsResponse(TypedDict, closed=True):
    flow_executions: NotRequired[
        "capo_appflow.types.flow_execution_list.FlowExecutionList"
    ]
    """<p> Returns a list of all instances when this flow was run. </p>"""
    next_token: NotRequired["capo_appflow.types.next_token.NextToken"]
    """<p> The pagination token for the next page of data. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeFlowExecutionRecordsResponse:
    out: DescribeFlowExecutionRecordsResponse = {}  # type: ignore[typeddict-item]
    if data.get("flowExecutions") is not None:
        import capo_appflow.types.flow_execution_list

        out["flow_executions"] = (
            capo_appflow.types.flow_execution_list._deserialize_json(
                data["flowExecutions"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
