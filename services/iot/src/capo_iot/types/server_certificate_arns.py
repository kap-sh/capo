"""Generated from Smithy shape ``com.amazonaws.iot#ServerCertificateArns``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.acm_certificate_arn

ServerCertificateArns: TypeAlias = list[
    "capo_iot.types.acm_certificate_arn.AcmCertificateArn"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ServerCertificateArns) -> list:
    return list(value)
