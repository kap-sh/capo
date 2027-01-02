"""Generated from Smithy shape ``com.amazonaws.lightsail#GetCertificatesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.certificate_summary_list
    import capo_lightsail.types.string


class GetCertificatesResult(TypedDict, closed=True):
    certificates: NotRequired[
        "capo_lightsail.types.certificate_summary_list.CertificateSummaryList"
    ]
    """<p>An object that describes certificates.</p>"""
    next_page_token: NotRequired["capo_lightsail.types.string.string"]
    """<p>If <code>NextPageToken</code> is returned there are more results available. The value of <code>NextPageToken</code> is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetCertificatesResult:
    out: GetCertificatesResult = {}  # type: ignore[typeddict-item]
    if data.get("certificates") is not None:
        import capo_lightsail.types.certificate_summary_list

        out["certificates"] = (
            capo_lightsail.types.certificate_summary_list._deserialize_aws_json_1_1(
                data["certificates"]
            )
        )
    if data.get("nextPageToken") is not None:
        out["next_page_token"] = data["nextPageToken"]
    return out
