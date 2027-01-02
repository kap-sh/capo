"""Generated from Smithy shape ``com.amazonaws.guardduty#DetectorFeature``."""

from typing import Literal, TypeAlias

DetectorFeature: TypeAlias = Literal[
    "S3_DATA_EVENTS",
    "EKS_AUDIT_LOGS",
    "EBS_MALWARE_PROTECTION",
    "RDS_LOGIN_EVENTS",
    "LAMBDA_NETWORK_LOGS",
    "EKS_RUNTIME_MONITORING",
    "RUNTIME_MONITORING",
    "AI_PROTECTION",
    "AI_ANALYST",
]


# --- restJson1 ser/de ---
def _serialize_json(value: DetectorFeature) -> str:
    return value
