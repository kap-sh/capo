"""Generated from Smithy shape ``com.amazonaws.iot#CertificateProviders``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.certificate_provider_summary

CertificateProviders: TypeAlias = list[
    "capo_iot.types.certificate_provider_summary.CertificateProviderSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CertificateProviders:
    import capo_iot.types.certificate_provider_summary

    out: CertificateProviders = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot.types.certificate_provider_summary._deserialize_json(item))
    return out
