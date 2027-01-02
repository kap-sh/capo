"""Generated from Smithy shape ``com.amazonaws.devopsagent#ListExecutionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_agent.types.execution_list


class ListExecutionsResponse(TypedDict, closed=True):
    executions: "capo_devops_agent.types.execution_list.ExecutionList"
    """<p>List of executions</p>"""
    next_token: NotRequired["str"]
    """<p>Token for retrieving the next page of results, if available</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListExecutionsResponse:
    out: ListExecutionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("executions") is not None:
        import capo_devops_agent.types.execution_list

        out["executions"] = capo_devops_agent.types.execution_list._deserialize_json(
            data["executions"]
        )
    else:
        out["executions"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
