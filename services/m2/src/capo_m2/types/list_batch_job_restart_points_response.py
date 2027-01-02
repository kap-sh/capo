"""Generated from Smithy shape ``com.amazonaws.m2#ListBatchJobRestartPointsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_m2.types.batch_job_step_list


class ListBatchJobRestartPointsResponse(TypedDict, closed=True):
    batch_job_steps: NotRequired["capo_m2.types.batch_job_step_list.BatchJobStepList"]
    """<p>Returns all the batch job steps and related information for a batch job that previously ran.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListBatchJobRestartPointsResponse:
    out: ListBatchJobRestartPointsResponse = {}  # type: ignore[typeddict-item]
    if data.get("batchJobSteps") is not None:
        import capo_m2.types.batch_job_step_list

        out["batch_job_steps"] = capo_m2.types.batch_job_step_list._deserialize_json(
            data["batchJobSteps"]
        )
    return out
