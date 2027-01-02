"""Generated from Smithy shape ``com.amazonaws.securitylake#AwsLogSourceName``."""

from typing import Literal, TypeAlias, cast

AwsLogSourceName: TypeAlias = Literal[
    "ROUTE53",
    "VPC_FLOW",
    "SH_FINDINGS",
    "CLOUD_TRAIL_MGMT",
    "LAMBDA_EXECUTION",
    "S3_DATA",
    "EKS_AUDIT",
    "WAF",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AwsLogSourceName) -> str:
    return value


def _deserialize_json(data: str) -> AwsLogSourceName:
    return cast(AwsLogSourceName, data)
