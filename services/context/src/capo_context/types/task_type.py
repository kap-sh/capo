"""Generated from Smithy shape ``com.amazonaws.context#TaskType``."""

from typing import Literal, TypeAlias, cast

"""<p>What a task does. Set by the <code>TaskInputConfiguration</code> member it is started with.</p>"""
TaskType: TypeAlias = Literal[
    "IMPORT_DATA_DICTIONARY",
    "IMPORT_VERIFIED_QUERIES",
    "IMPORT_ONTOLOGY",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TaskType) -> str:
    return value


def _deserialize_cbor(data: str) -> TaskType:
    return cast(TaskType, data)
