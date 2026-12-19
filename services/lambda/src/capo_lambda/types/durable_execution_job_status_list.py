"""Generated from Smithy shape ``com.amazonaws.lambda#DurableExecutionJobStatusList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lambda.types.durable_execution_job_status

DurableExecutionJobStatusList: TypeAlias = list[
    "capo_lambda.types.durable_execution_job_status.DurableExecutionJobStatus"
]


# --- restJson1 ser/de ---
def serialize_json(value: DurableExecutionJobStatusList) -> list:
    import capo_lambda.types.durable_execution_job_status

    out: list = []
    for item in value:
        out.append(capo_lambda.types.durable_execution_job_status.serialize_json(item))
    return out


def deserialize_json(data: list) -> DurableExecutionJobStatusList:
    import capo_lambda.types.durable_execution_job_status

    out: DurableExecutionJobStatusList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lambda.types.durable_execution_job_status.deserialize_json(item)
        )
    return out
