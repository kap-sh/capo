"""Generated from Smithy shape ``com.amazonaws.acm#AcmCertificateArnMatch``."""

from typing import Literal, TypeAlias

"""Which certificates of an ACM certificate a search matches. Values can be added; clients must accept values they do not know."""
AcmCertificateArnMatch: TypeAlias = Literal[
    "CURRENT",
    "ANY",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AcmCertificateArnMatch) -> str:
    return value
