"""Generated from Smithy shape ``com.amazonaws.acm#AcmUpdateStatus``."""

from typing import Literal, TypeAlias, cast

"""Where an AWS Certificate Manager (ACM) update is. For what each value means, see UpdateStatus in the AWS Certificate Manager API Reference. Values can be added; clients must accept values they do not know."""
AcmUpdateStatus: TypeAlias = Literal[
    "PENDING_DOMAIN_VALIDATION",
    "SUCCESS",
    "FAILED",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AcmUpdateStatus) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> AcmUpdateStatus:
    return cast(AcmUpdateStatus, data)
