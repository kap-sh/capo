"""Generated from Smithy shape ``com.amazonaws.assurance#TaskFilterName``."""

from typing import Literal, TypeAlias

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
def _serialize_cbor(value: TaskFilterName) -> str:
    return value
