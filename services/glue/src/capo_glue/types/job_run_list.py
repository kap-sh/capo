"""Generated from Smithy shape ``com.amazonaws.glue#JobRunList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.job_run

JobRunList: TypeAlias = list["capo_glue.types.job_run.JobRun"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> JobRunList:
    import capo_glue.types.job_run

    out: JobRunList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.job_run._deserialize_aws_json_1_1(item))
    return out
