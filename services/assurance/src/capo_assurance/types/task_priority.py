"""Generated from Smithy shape ``com.amazonaws.assurance#TaskPriority``."""

from typing import Literal, TypeAlias, cast

"""<p>The relative priority of the task.</p>"""
TaskPriority: TypeAlias = Literal[
    "HIGH",
    "MEDIUM",
    "LOW",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TaskPriority) -> str:
    return value


def _deserialize_cbor(data: str) -> TaskPriority:
    return cast(TaskPriority, data)
