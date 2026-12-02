"""Generated from Smithy shape ``com.amazonaws.sts#GetCertificateRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_sts._protocol.xml import Element

if TYPE_CHECKING:
    import capo_sts.types.certificate_signing_request_type
    import capo_sts.types.workload_identity_certificate_max_duration_seconds_type


class GetCertificateRequest(TypedDict, closed=True):
    certificate_signing_request: (
        "capo_sts.types.certificate_signing_request_type.certificateSigningRequestType"
    )
    """<p>A PEM-encoded PKCS #10 certificate signing request (CSR) that contains the public key for the certificate. The CSR must be signed with the matching private key.</p> <p>Amazon Web Services STS uses only the public key from the CSR. Amazon Web Services STS ignores the subject, subject alternative names (SANs), and requested extensions in the CSR. The signing algorithm of the certificate is set by the signer of the workload identity provider, not by the CSR.</p> <p>The CSR can be up to 32,768 characters long. If the CSR is blank, can't be parsed, has a signature that doesn't verify, or uses a key type or key size that the signer doesn't support, the request fails with <code>MalformedCertificateSigningRequestException</code>.</p>"""
    max_duration_seconds: NotRequired[
        "capo_sts.types.workload_identity_certificate_max_duration_seconds_type.workloadIdentityCertificateMaxDurationSecondsType"
    ]
    """<p>The time, in seconds, that the certificate is valid. The value can range from 3,600 seconds (1 hour) to 43,200 seconds (12 hours). If you don't specify a value, the certificate is valid for 43,200 seconds (12 hours).</p> <p>The expiration of the calling session doesn't limit this value. The certificate can remain valid after the session that requested it expires. This differs from <code>GetWebIdentityToken</code>, which rejects a token duration that ends after the calling session expires.</p>"""


# --- awsQuery ser/de ---
def serialize_query(
    value: GetCertificateRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append(
        (
            f"{key_prefix}CertificateSigningRequest",
            str(value["certificate_signing_request"]),
        )
    )
    if "max_duration_seconds" in value:
        pairs.append(
            (f"{key_prefix}MaxDurationSeconds", str(value["max_duration_seconds"]))
        )


def deserialize_query(el: Element) -> GetCertificateRequest:
    out: GetCertificateRequest = {}  # type: ignore[typeddict-item]
    child_certificate_signing_request = el.find("CertificateSigningRequest")
    if child_certificate_signing_request is not None:
        out["certificate_signing_request"] = str(
            child_certificate_signing_request.text or ""
        )
    else:
        out["certificate_signing_request"] = ""
    child_max_duration_seconds = el.find("MaxDurationSeconds")
    if child_max_duration_seconds is not None:
        out["max_duration_seconds"] = int(child_max_duration_seconds.text or "")
    return out
