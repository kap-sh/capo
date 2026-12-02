"""Generated from Smithy shape ``com.amazonaws.assurance#TaskStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>The current lifecycle state of the task.</p>"""
TaskStatus: TypeAlias = Literal[
    "OPEN",
    "PENDING",
    "COMPLETED",
    "CANCELLED",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: TaskStatus) -> str:
    return value


def deserialize_cbor(data: str) -> TaskStatus:
    return cast(TaskStatus, data)
