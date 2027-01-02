"""Generated from Smithy shape ``com.amazonaws.batch#JobDependencyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_batch.types.job_dependency

JobDependencyList: TypeAlias = list["capo_batch.types.job_dependency.JobDependency"]


# --- restJson1 ser/de ---
def _serialize_json(value: JobDependencyList) -> list:
    import capo_batch.types.job_dependency

    out: list = []
    for item in value:
        out.append(capo_batch.types.job_dependency._serialize_json(item))
    return out


def _deserialize_json(data: list) -> JobDependencyList:
    import capo_batch.types.job_dependency

    out: JobDependencyList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_batch.types.job_dependency._deserialize_json(item))
    return out
