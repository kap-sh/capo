"""Generated from Smithy shape ``com.amazonaws.lightsail#CertificateStatusList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lightsail.types.certificate_status

CertificateStatusList: TypeAlias = list[
    "capo_lightsail.types.certificate_status.CertificateStatus"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CertificateStatusList) -> list:
    import capo_lightsail.types.certificate_status

    out: list = []
    for item in value:
        out.append(
            capo_lightsail.types.certificate_status._serialize_aws_json_1_1(item)
        )
    return out
