"""Generated from Smithy shape ``com.amazonaws.acm#ListCertificatesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_acm.types.certificate_summary_list
    import capo_acm.types.next_token


class ListCertificatesResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_acm.types.next_token.NextToken"]
    """<p>When the list is truncated, this value is present and contains the value to use for the <code>NextToken</code> parameter in a subsequent pagination request.</p>"""
    certificate_summary_list: NotRequired[
        "capo_acm.types.certificate_summary_list.CertificateSummaryList"
    ]
    """<p>A list of ACM certificates.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListCertificatesResponse:
    out: ListCertificatesResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("CertificateSummaryList") is not None:
        import capo_acm.types.certificate_summary_list

        out["certificate_summary_list"] = (
            capo_acm.types.certificate_summary_list._deserialize_aws_json_1_1(
                data["CertificateSummaryList"]
            )
        )
    return out
