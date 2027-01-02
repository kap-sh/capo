"""Generated from Smithy shape ``com.amazonaws.acm#GetCertificateResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_acm.types.certificate_body
    import capo_acm.types.certificate_chain


class GetCertificateResponse(TypedDict, closed=True):
    certificate: NotRequired["capo_acm.types.certificate_body.CertificateBody"]
    """<p>The ACM-issued certificate corresponding to the ARN specified as input.</p>"""
    certificate_chain: NotRequired["capo_acm.types.certificate_chain.CertificateChain"]
    """<p>Certificates forming the requested certificate's chain of trust. The chain consists of the certificate of the issuing CA and the intermediate certificates of any other subordinate CAs. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetCertificateResponse:
    out: GetCertificateResponse = {}  # type: ignore[typeddict-item]
    if data.get("Certificate") is not None:
        out["certificate"] = data["Certificate"]
    if data.get("CertificateChain") is not None:
        out["certificate_chain"] = data["CertificateChain"]
    return out
