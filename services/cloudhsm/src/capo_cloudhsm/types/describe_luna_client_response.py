"""Generated from Smithy shape ``com.amazonaws.cloudhsm#DescribeLunaClientResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudhsm.types.certificate
    import capo_cloudhsm.types.certificate_fingerprint
    import capo_cloudhsm.types.client_arn
    import capo_cloudhsm.types.label
    import capo_cloudhsm.types.timestamp


class DescribeLunaClientResponse(TypedDict, closed=True):
    client_arn: NotRequired["capo_cloudhsm.types.client_arn.ClientArn"]
    """<p>The ARN of the client.</p>"""
    certificate: NotRequired["capo_cloudhsm.types.certificate.Certificate"]
    """<p>The certificate installed on the HSMs used by this client.</p>"""
    certificate_fingerprint: NotRequired[
        "capo_cloudhsm.types.certificate_fingerprint.CertificateFingerprint"
    ]
    """<p>The certificate fingerprint.</p>"""
    last_modified_timestamp: NotRequired["capo_cloudhsm.types.timestamp.Timestamp"]
    """<p>The date and time the client was last modified.</p>"""
    label: NotRequired["capo_cloudhsm.types.label.Label"]
    """<p>The label of the client.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeLunaClientResponse:
    out: DescribeLunaClientResponse = {}  # type: ignore[typeddict-item]
    if data.get("ClientArn") is not None:
        out["client_arn"] = data["ClientArn"]
    if data.get("Certificate") is not None:
        out["certificate"] = data["Certificate"]
    if data.get("CertificateFingerprint") is not None:
        out["certificate_fingerprint"] = data["CertificateFingerprint"]
    if data.get("LastModifiedTimestamp") is not None:
        out["last_modified_timestamp"] = data["LastModifiedTimestamp"]
    if data.get("Label") is not None:
        out["label"] = data["Label"]
    return out
