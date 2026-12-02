"""Generated from Smithy shape ``com.amazonaws.sts#GetCertificateResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_sts._protocol.xml import Element

if TYPE_CHECKING:
    import capo_sts.types.certificate_body_type
    import capo_sts.types.date_type
    import capo_sts.types.workload_identity_subject_type


class GetCertificateResponse(TypedDict, closed=True):
    certificate: NotRequired["capo_sts.types.certificate_body_type.certificateBodyType"]
    """<p>The issued X.509 certificate (X509-SVID), PEM-encoded. The certificate has an empty subject distinguished name (DN) and one URI subject alternative name (SAN) that contains the SPIFFE ID of the workload. You can use the certificate for both client and server authentication.</p>"""
    certificate_chain: NotRequired[
        "capo_sts.types.certificate_body_type.certificateBodyType"
    ]
    """<p>The PEM-encoded certificate chain that links the certificate to the root certificate authority (CA), in the same format that Amazon Web Services Private CA returns. The chain can include the root CA certificate. Don't use the chain as a source of trust anchors. To get the trust anchors for the provider, call <a>GetTrustBundles</a>.</p>"""
    not_before: NotRequired["capo_sts.types.date_type.dateType"]
    """<p>The date and time, in UTC, when the certificate becomes valid. To allow for differences between clocks, Amazon Web Services STS sets this to five minutes before it issues the certificate.</p>"""
    not_after: NotRequired["capo_sts.types.date_type.dateType"]
    """<p>The date and time, in UTC, when the certificate expires. This is <code>MaxDurationSeconds</code> after Amazon Web Services STS issued the certificate, or 12 hours if you didn't specify <code>MaxDurationSeconds</code>.</p>"""
    subject: NotRequired[
        "capo_sts.types.workload_identity_subject_type.workloadIdentitySubjectType"
    ]
    """<p>The SPIFFE ID of the workload, for example <code>spiffe://example.org/payments/checkout</code>. This is the same value as the URI subject alternative name (SAN) of the certificate, and comes from the calling session.</p>"""


# --- awsQuery ser/de ---
def serialize_query(
    value: GetCertificateResponse, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "certificate" in value:
        pairs.append((f"{key_prefix}Certificate", str(value["certificate"])))
    if "certificate_chain" in value:
        pairs.append((f"{key_prefix}CertificateChain", str(value["certificate_chain"])))
    if "not_before" in value:
        import capo_sts.types.date_type

        capo_sts.types.date_type.serialize_query(
            value["not_before"], pairs, f"{key_prefix}NotBefore"
        )
    if "not_after" in value:
        import capo_sts.types.date_type

        capo_sts.types.date_type.serialize_query(
            value["not_after"], pairs, f"{key_prefix}NotAfter"
        )
    if "subject" in value:
        pairs.append((f"{key_prefix}Subject", str(value["subject"])))


def deserialize_query(el: Element) -> GetCertificateResponse:
    out: GetCertificateResponse = {}  # type: ignore[typeddict-item]
    child_certificate = el.find("Certificate")
    if child_certificate is not None:
        out["certificate"] = str(child_certificate.text or "")
    child_certificate_chain = el.find("CertificateChain")
    if child_certificate_chain is not None:
        out["certificate_chain"] = str(child_certificate_chain.text or "")
    child_not_before = el.find("NotBefore")
    if child_not_before is not None:
        import capo_sts.types.date_type

        out["not_before"] = capo_sts.types.date_type.deserialize_query(child_not_before)
    child_not_after = el.find("NotAfter")
    if child_not_after is not None:
        import capo_sts.types.date_type

        out["not_after"] = capo_sts.types.date_type.deserialize_query(child_not_after)
    child_subject = el.find("Subject")
    if child_subject is not None:
        out["subject"] = str(child_subject.text or "")
    return out
