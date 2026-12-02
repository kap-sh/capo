"""Generated from Smithy shape ``com.amazonaws.context#TaskStatusReasonCode``."""

from typing import Literal, TypeAlias, cast

"""<p>Why a task is FAILED.</p>"""
TaskStatusReasonCode: TypeAlias = Literal[
    "GRAPH_NOT_ACTIVE",
    "ONTOLOGY_INVALID",
    "ONTOLOGY_IMPORT_UNAVAILABLE",
    "ONTOLOGY_ALREADY_IMPORTED",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: TaskStatusReasonCode) -> str:
    return value


def deserialize_cbor(data: str) -> TaskStatusReasonCode:
    return cast(TaskStatusReasonCode, data)
