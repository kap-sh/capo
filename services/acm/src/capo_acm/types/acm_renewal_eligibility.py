"""Generated from Smithy shape ``com.amazonaws.acm#AcmRenewalEligibility``."""

from typing import Literal, TypeAlias, cast

"""Whether AWS Certificate Manager (ACM) can renew a certificate. For what each value means, see RenewalEligibility in the AWS Certificate Manager API Reference. Values can be added; clients must accept values they do not know."""
AcmRenewalEligibility: TypeAlias = Literal[
    "ELIGIBLE",
    "INELIGIBLE",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AcmRenewalEligibility) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> AcmRenewalEligibility:
    return cast(AcmRenewalEligibility, data)
