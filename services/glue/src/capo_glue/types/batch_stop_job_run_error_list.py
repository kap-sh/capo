"""Generated from Smithy shape ``com.amazonaws.glue#BatchStopJobRunErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.batch_stop_job_run_error

BatchStopJobRunErrorList: TypeAlias = list[
    "capo_glue.types.batch_stop_job_run_error.BatchStopJobRunError"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> BatchStopJobRunErrorList:
    import capo_glue.types.batch_stop_job_run_error

    out: BatchStopJobRunErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_glue.types.batch_stop_job_run_error._deserialize_aws_json_1_1(item)
        )
    return out
