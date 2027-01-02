"""Generated from Smithy shape ``com.amazonaws.rtbfabric#CertificateAssociationSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rtbfabric.types.certificate_association_summary

CertificateAssociationSummaryList: TypeAlias = list[
    "capo_rtbfabric.types.certificate_association_summary.CertificateAssociationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CertificateAssociationSummaryList:
    import capo_rtbfabric.types.certificate_association_summary

    out: CertificateAssociationSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_rtbfabric.types.certificate_association_summary._deserialize_json(item)
        )
    return out
