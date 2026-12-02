"""Generated from Smithy shape ``com.amazonaws.assurance#EvidenceStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>The lifecycle or scan state of an evidence item. Your code should handle values that aren't listed.</p>"""
EvidenceStatus: TypeAlias = Literal[
    "VALID",
    "SCANNING",
    "QUARANTINED",
    "SCAN_FAILED",
    "NOT_AUTO_ANALYZED",
    "VALID_AUTO_ANALYZED",
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: EvidenceStatus) -> str:
    return value


def deserialize_cbor(data: str) -> EvidenceStatus:
    return cast(EvidenceStatus, data)
