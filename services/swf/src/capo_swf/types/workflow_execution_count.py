"""Generated from Smithy shape ``com.amazonaws.swf#WorkflowExecutionCount``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_swf.types.count
    import capo_swf.types.truncated


class WorkflowExecutionCount(TypedDict, closed=True):
    count: "capo_swf.types.count.Count"
    """<p>The number of workflow executions.</p>"""
    truncated: "capo_swf.types.truncated.Truncated"
    """<p>If set to true, indicates that the actual count was more than the maximum supported by this API and the count returned is the truncated value.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> WorkflowExecutionCount:
    out: WorkflowExecutionCount = {}  # type: ignore[typeddict-item]
    if data.get("count") is not None:
        out["count"] = data["count"]
    else:
        out["count"] = 0
    if data.get("truncated") is not None:
        out["truncated"] = data["truncated"]
    else:
        out["truncated"] = False
    return out
