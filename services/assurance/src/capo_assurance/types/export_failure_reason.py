"""Generated from Smithy shape ``com.amazonaws.assurance#ExportFailureReason``."""

from typing import Literal, TypeAlias, cast

"""<p>Why an assessment report export failed.</p>"""
ExportFailureReason: TypeAlias = Literal[
    "SYSTEM_ERROR",
    "ENCRYPTED_CONTENT_UNREADABLE",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ExportFailureReason) -> str:
    return value


def deserialize_cbor(data: str) -> ExportFailureReason:
    return cast(ExportFailureReason, data)
