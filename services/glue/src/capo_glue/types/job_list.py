"""Generated from Smithy shape ``com.amazonaws.glue#JobList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.job

JobList: TypeAlias = list["capo_glue.types.job.Job"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> JobList:
    import capo_glue.types.job

    out: JobList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.job._deserialize_aws_json_1_1(item))
    return out


def _redact_sensitive(value: JobList) -> list[Any]:
    import capo_glue.types.job

    return [capo_glue.types.job._redact_sensitive(item) for item in value]
