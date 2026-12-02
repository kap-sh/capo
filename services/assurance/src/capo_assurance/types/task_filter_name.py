"""Generated from Smithy shape ``com.amazonaws.assurance#TaskFilterName``."""

from typing import Literal, TypeAlias, cast

"""<p>An attribute of a task that <code>ListTasks</code> can filter on.</p>"""
TaskFilterName: TypeAlias = Literal[
    "framework",
    "framework-version",
    "control-id",
    "task-id",
    "status",
    "priority",
    "assessment-id",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: TaskFilterName) -> str:
    return value


def deserialize_cbor(data: str) -> TaskFilterName:
    return cast(TaskFilterName, data)
