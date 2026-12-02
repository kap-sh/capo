"""Generated from Smithy shape ``com.amazonaws.acm#AcmFailureReason``."""

from typing import Literal, TypeAlias, cast

"""Why an AWS Certificate Manager (ACM) renewal failed, as ACM reports it in RenewalSummary.RenewalStatusReason. For what each value means, see FailureReason in the AWS Certificate Manager API Reference. Values can be added; clients must accept values they do not know."""
AcmFailureReason: TypeAlias = Literal[
    "NO_AVAILABLE_CONTACTS",
    "ADDITIONAL_VERIFICATION_REQUIRED",
    "DOMAIN_NOT_ALLOWED",
    "INVALID_PUBLIC_DOMAIN",
    "DOMAIN_VALIDATION_DENIED",
    "CAA_ERROR",
    "PCA_LIMIT_EXCEEDED",
    "PCA_INVALID_ARN",
    "PCA_INVALID_STATE",
    "PCA_REQUEST_FAILED",
    "PCA_NAME_CONSTRAINTS_VALIDATION",
    "PCA_RESOURCE_NOT_FOUND",
    "PCA_INVALID_ARGS",
    "PCA_INVALID_DURATION",
    "PCA_ACCESS_DENIED",
    "SLR_NOT_FOUND",
    "OTHER",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AcmFailureReason) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> AcmFailureReason:
    return cast(AcmFailureReason, data)
