"""Generated from Smithy shape ``com.amazonaws.acm#CertificateHealthSeverity``."""

from typing import Literal, TypeAlias, cast

"""A certificate's health. A series is the set of certificates that one ACM certificate holds across renewals and reimports. The value is the highest severity among the open findings of the series in which the certificate is a current certificate. Other values say why the certificate has no open findings, or that its findings have not been evaluated yet. Values can be added; clients must accept values they do not know."""
CertificateHealthSeverity: TypeAlias = Literal[
    "CRITICAL",
    "HIGH",
    "MEDIUM",
    "LOW",
    "INFORMATIONAL",
    "HEALTHY",
    "NOT_APPLICABLE",
    "NOT_EVALUATED",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CertificateHealthSeverity) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> CertificateHealthSeverity:
    return cast(CertificateHealthSeverity, data)
