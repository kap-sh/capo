"""Generated from Smithy shape ``com.amazonaws.acm#CertificateSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_acm.types.certificate_summary

CertificateSummaryList: TypeAlias = list[
    "capo_acm.types.certificate_summary.CertificateSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> CertificateSummaryList:
    import capo_acm.types.certificate_summary

    out: CertificateSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_acm.types.certificate_summary._deserialize_aws_json_1_1(item))
    return out
