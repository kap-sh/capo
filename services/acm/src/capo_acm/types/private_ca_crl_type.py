"""Generated from Smithy shape ``com.amazonaws.acm#PrivateCaCrlType``."""

from typing import Literal, TypeAlias

"""Whether a certificate authority publishes one CRL or several. For what each value means, see CrlType in the AWS Private Certificate Authority API Reference. Values can be added; clients must accept values they do not know."""
PrivateCaCrlType: TypeAlias = Literal[
    "COMPLETE",
    "PARTITIONED",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PrivateCaCrlType) -> str:
    return value
