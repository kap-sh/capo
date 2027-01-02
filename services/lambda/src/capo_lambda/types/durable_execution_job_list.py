"""Generated from Smithy shape ``com.amazonaws.lambda#DurableExecutionJobList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lambda.types.durable_execution_job

DurableExecutionJobList: TypeAlias = list[
    "capo_lambda.types.durable_execution_job.DurableExecutionJob"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DurableExecutionJobList:
    import capo_lambda.types.durable_execution_job

    out: DurableExecutionJobList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lambda.types.durable_execution_job._deserialize_json(item))
    return out
