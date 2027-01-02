"""Generated from Smithy shape ``com.amazonaws.acm#CertificateSearchResultList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_acm.types.certificate_search_result

CertificateSearchResultList: TypeAlias = list[
    "capo_acm.types.certificate_search_result.CertificateSearchResult"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> CertificateSearchResultList:
    import capo_acm.types.certificate_search_result

    out: CertificateSearchResultList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_acm.types.certificate_search_result._deserialize_aws_json_1_1(item)
        )
    return out
