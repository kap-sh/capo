"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#TaskStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>The status of a task. <code>IN_PROGRESS</code> means the task is still running, <code>COMPLETE</code> means it finished successfully, and <code>FAILED</code> means it encountered an error.</p>"""
TaskStatus: TypeAlias = Literal[
    "IN_PROGRESS",
    "COMPLETE",
    "FAILED",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: TaskStatus) -> str:
    return value


def _deserialize_aws_json_1_0(data: str) -> TaskStatus:
    return cast(TaskStatus, data)
