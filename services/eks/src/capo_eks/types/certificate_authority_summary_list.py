"""Generated from Smithy shape ``com.amazonaws.eks#CertificateAuthoritySummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_eks.types.certificate_authority_summary

CertificateAuthoritySummaryList: TypeAlias = list[
    "capo_eks.types.certificate_authority_summary.CertificateAuthoritySummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CertificateAuthoritySummaryList:
    import capo_eks.types.certificate_authority_summary

    out: CertificateAuthoritySummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_eks.types.certificate_authority_summary._deserialize_json(item))
    return out
