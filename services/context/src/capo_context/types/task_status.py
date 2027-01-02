"""Generated from Smithy shape ``com.amazonaws.context#TaskStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>The status of a task. Valid values:</p> <ul> <li> <p> <code>PENDING</code> - The task hasn't started.</p> </li> <li> <p> <code>IN_PROGRESS</code> - The task is running.</p> </li> <li> <p> <code>COMPLETED</code> - The task finished. This status is final.</p> </li> <li> <p> <code>FAILED</code> - The task failed. This status is final.</p> </li> <li> <p> <code>CANCELLED</code> - The task was canceled. This status is final.</p> </li> <li> <p> <code>CANCELLING</code> - You called <code>CancelTask</code>, and the task hasn't stopped yet.</p> </li> </ul> <p>A task moves from <code>PENDING</code> to <code>IN_PROGRESS</code>, and then to <code>COMPLETED</code>, <code>FAILED</code>, or <code>CANCELLED</code>.</p>"""
TaskStatus: TypeAlias = Literal[
    "PENDING",
    "IN_PROGRESS",
    "COMPLETED",
    "FAILED",
    "CANCELLING",
    "CANCELLED",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TaskStatus) -> str:
    return value


def _deserialize_cbor(data: str) -> TaskStatus:
    return cast(TaskStatus, data)
