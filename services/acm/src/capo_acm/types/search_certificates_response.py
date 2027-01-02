"""Generated from Smithy shape ``com.amazonaws.acm#SearchCertificatesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_acm.types.certificate_search_result_list
    import capo_acm.types.next_token


class SearchCertificatesResponse(TypedDict, closed=True):
    results: NotRequired[
        "capo_acm.types.certificate_search_result_list.CertificateSearchResultList"
    ]
    """<p>A list of certificate search results containing certificate ARNs, X.509 attributes, and ACM metadata.</p>"""
    next_token: NotRequired["capo_acm.types.next_token.NextToken"]
    """<p>When the list is truncated, this value is present and contains the value to use for the <code>NextToken</code> parameter in a subsequent pagination request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SearchCertificatesResponse:
    out: SearchCertificatesResponse = {}  # type: ignore[typeddict-item]
    if data.get("Results") is not None:
        import capo_acm.types.certificate_search_result_list

        out["results"] = (
            capo_acm.types.certificate_search_result_list._deserialize_aws_json_1_1(
                data["Results"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
