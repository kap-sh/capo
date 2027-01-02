"""Generated from Smithy shape ``com.amazonaws.guardduty#DetectorFeatureResult``."""

from typing import Literal, TypeAlias, cast

DetectorFeatureResult: TypeAlias = Literal[
    "FLOW_LOGS",
    "CLOUD_TRAIL",
    "DNS_LOGS",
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
def _deserialize_json(data: str) -> DetectorFeatureResult:
    return cast(DetectorFeatureResult, data)
