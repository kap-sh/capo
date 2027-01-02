"""Generated from Smithy shape ``com.amazonaws.iot#DescribeJobExecutionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.job_execution


class DescribeJobExecutionResponse(TypedDict, closed=True):
    execution: NotRequired["capo_iot.types.job_execution.JobExecution"]
    """<p>Information about the job execution.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeJobExecutionResponse:
    out: DescribeJobExecutionResponse = {}  # type: ignore[typeddict-item]
    if data.get("execution") is not None:
        import capo_iot.types.job_execution

        out["execution"] = capo_iot.types.job_execution._deserialize_json(
            data["execution"]
        )
    return out
