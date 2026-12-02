"""Generated from Smithy shape ``com.amazonaws.acm#AcmRenewalStatus``."""

from typing import Literal, TypeAlias, cast

"""Where an AWS Certificate Manager (ACM) renewal is. For what each value means, see RenewalStatus in the AWS Certificate Manager API Reference. Values can be added; clients must accept values they do not know."""
AcmRenewalStatus: TypeAlias = Literal[
    "PENDING_AUTO_RENEWAL",
    "PENDING_VALIDATION",
    "SUCCESS",
    "FAILED",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AcmRenewalStatus) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> AcmRenewalStatus:
    return cast(AcmRenewalStatus, data)
