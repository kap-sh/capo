"""Generated from Smithy shape ``com.amazonaws.amplifygen3#CertificateStatus``."""

from typing import Literal, TypeAlias, cast

CertificateStatus: TypeAlias = Literal[
    "PENDING_VERIFICATION",
    "ISSUED",
    "FAILED",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> CertificateStatus:
    return cast(CertificateStatus, data)
