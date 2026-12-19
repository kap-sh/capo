"""Generated from Smithy shape ``com.amazonaws.lambda#DurableExecutionJobList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lambda.types.durable_execution_job

DurableExecutionJobList: TypeAlias = list[
    "capo_lambda.types.durable_execution_job.DurableExecutionJob"
]


# --- restJson1 ser/de ---
def serialize_json(value: DurableExecutionJobList) -> list:
    import capo_lambda.types.durable_execution_job

    out: list = []
    for item in value:
        out.append(capo_lambda.types.durable_execution_job.serialize_json(item))
    return out


def deserialize_json(data: list) -> DurableExecutionJobList:
    import capo_lambda.types.durable_execution_job

    out: DurableExecutionJobList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lambda.types.durable_execution_job.deserialize_json(item))
    return out
