"""Generated from Smithy shape ``com.amazonaws.assurance#JournalRecordType``."""

from typing import Literal, TypeAlias, cast

"""<p>The kind of journal record. Your code should handle values that aren't listed.</p>"""
JournalRecordType: TypeAlias = Literal[
    "phase_start",
    "narrative",
    "thinking",
    "tool_start",
    "tool_result",
    "executed_scan_plan",
    "error",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: JournalRecordType) -> str:
    return value


def deserialize_cbor(data: str) -> JournalRecordType:
    return cast(JournalRecordType, data)
