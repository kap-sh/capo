"""Generated from Smithy shape ``com.amazonaws.iot#CertificateProviderAccountDefaultForOperations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.certificate_provider_operation

CertificateProviderAccountDefaultForOperations: TypeAlias = list[
    "capo_iot.types.certificate_provider_operation.CertificateProviderOperation"
]


# --- restJson1 ser/de ---
def _serialize_json(value: CertificateProviderAccountDefaultForOperations) -> list:
    import capo_iot.types.certificate_provider_operation

    out: list = []
    for item in value:
        out.append(capo_iot.types.certificate_provider_operation._serialize_json(item))
    return out


def _deserialize_json(data: list) -> CertificateProviderAccountDefaultForOperations:
    import capo_iot.types.certificate_provider_operation

    out: CertificateProviderAccountDefaultForOperations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iot.types.certificate_provider_operation._deserialize_json(item)
        )
    return out
