"""Generated from Smithy shape ``com.amazonaws.assurance#ExportStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>The lifecycle state of an assessment report export.</p>"""
ExportStatus: TypeAlias = Literal[
    "QUEUED",
    "IN_PROGRESS",
    "COMPLETED",
    "FAILED",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ExportStatus) -> str:
    return value


def deserialize_cbor(data: str) -> ExportStatus:
    return cast(ExportStatus, data)
