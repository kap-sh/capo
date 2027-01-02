"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsCertificateManagerCertificateExtendedKeyUsages``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.aws_certificate_manager_certificate_extended_key_usage

AwsCertificateManagerCertificateExtendedKeyUsages: TypeAlias = list[
    "capo_securityhub.types.aws_certificate_manager_certificate_extended_key_usage.AwsCertificateManagerCertificateExtendedKeyUsage"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AwsCertificateManagerCertificateExtendedKeyUsages) -> list:
    import capo_securityhub.types.aws_certificate_manager_certificate_extended_key_usage

    out: list = []
    for item in value:
        out.append(
            capo_securityhub.types.aws_certificate_manager_certificate_extended_key_usage._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> AwsCertificateManagerCertificateExtendedKeyUsages:
    import capo_securityhub.types.aws_certificate_manager_certificate_extended_key_usage

    out: AwsCertificateManagerCertificateExtendedKeyUsages = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.aws_certificate_manager_certificate_extended_key_usage._deserialize_json(
                item
            )
        )
    return out
