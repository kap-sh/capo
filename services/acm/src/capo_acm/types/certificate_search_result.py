"""Generated from Smithy shape ``com.amazonaws.acm#CertificateSearchResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_acm.types.arn
    import capo_acm.types.certificate_metadata
    import capo_acm.types.x509_attributes


class CertificateSearchResult(TypedDict, closed=True):
    certificate_arn: NotRequired["capo_acm.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the certificate.</p>"""
    x509_attributes: NotRequired["capo_acm.types.x509_attributes.X509Attributes"]
    """<p>X.509 certificate attributes such as subject, issuer, and validity period.</p>"""
    certificate_metadata: NotRequired[
        "capo_acm.types.certificate_metadata.CertificateMetadata"
    ]
    """<p>ACM-specific metadata about the certificate.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CertificateSearchResult:
    out: CertificateSearchResult = {}  # type: ignore[typeddict-item]
    if data.get("CertificateArn") is not None:
        out["certificate_arn"] = data["CertificateArn"]
    if data.get("X509Attributes") is not None:
        import capo_acm.types.x509_attributes

        out["x509_attributes"] = (
            capo_acm.types.x509_attributes._deserialize_aws_json_1_1(
                data["X509Attributes"]
            )
        )
    if data.get("CertificateMetadata") is not None:
        import capo_acm.types.certificate_metadata

        out["certificate_metadata"] = (
            capo_acm.types.certificate_metadata._deserialize_aws_json_1_1(
                data["CertificateMetadata"]
            )
        )
    return out
