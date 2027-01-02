"""Generated from Smithy shape ``com.amazonaws.ecrpublic#ScanStatus``."""

from typing import Literal, TypeAlias, cast

ScanStatus: TypeAlias = Literal[
    "FAILED",
    "UNSUPPORTED_IMAGE",
    "ACTIVE",
    "COMPLETE",
    "PENDING",
    "SCAN_ELIGIBILITY_EXPIRED",
    "FINDINGS_UNAVAILABLE",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> ScanStatus:
    return cast(ScanStatus, data)
