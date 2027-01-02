"""Generated from Smithy shape ``com.amazonaws.deadline#TaskRunStatusCounts``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.integer
    import capo_deadline.types.task_run_status

TaskRunStatusCounts: TypeAlias = dict[
    "capo_deadline.types.task_run_status.TaskRunStatus",
    "capo_deadline.types.integer.Integer",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TaskRunStatusCounts:
    out: TaskRunStatusCounts = {}
    for key, value in data.items():
        import capo_deadline.types.task_run_status

        if value is None:
            continue
        out[capo_deadline.types.task_run_status._deserialize_json(key)] = value
    return out
