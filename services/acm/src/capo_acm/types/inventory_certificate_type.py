"""Generated from Smithy shape ``com.amazonaws.acm#InventoryCertificateType``."""

from typing import Literal, TypeAlias, cast

"""What kind of certificate a certificate is, for grouping counts. A certificate has exactly one type. If more than one type applies, the first in this order takes precedence: IMPORTED, ACME, PUBLIC_TLS, PRIVATE_TLS, then OTHER. For example, a certificate exported from ACM and imported again is IMPORTED. An ACME-managed ACM certificate is ACME, never PUBLIC_TLS. Values can be added; clients must accept values they do not know."""
InventoryCertificateType: TypeAlias = Literal[
    "PUBLIC_TLS",
    "PRIVATE_TLS",
    "ACME",
    "IMPORTED",
    "OTHER",
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: InventoryCertificateType) -> str:
    return value


def deserialize_aws_json_1_1(data: str) -> InventoryCertificateType:
    return cast(InventoryCertificateType, data)
