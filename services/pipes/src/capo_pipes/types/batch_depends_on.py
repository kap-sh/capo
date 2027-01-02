"""Generated from Smithy shape ``com.amazonaws.pipes#BatchDependsOn``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pipes.types.batch_job_dependency

BatchDependsOn: TypeAlias = list[
    "capo_pipes.types.batch_job_dependency.BatchJobDependency"
]


# --- restJson1 ser/de ---
def _serialize_json(value: BatchDependsOn) -> list:
    import capo_pipes.types.batch_job_dependency

    out: list = []
    for item in value:
        out.append(capo_pipes.types.batch_job_dependency._serialize_json(item))
    return out


def _deserialize_json(data: list) -> BatchDependsOn:
    import capo_pipes.types.batch_job_dependency

    out: BatchDependsOn = []
    for item in data:
        if item is None:
            continue
        out.append(capo_pipes.types.batch_job_dependency._deserialize_json(item))
    return out
