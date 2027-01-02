"""Generated from Smithy shape ``com.amazonaws.acm#AcmCertificateOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_acm.types.acm_certificate_export
    import capo_acm.types.acm_validation_method


class AcmCertificateOptions(TypedDict, closed=True):
    export: NotRequired["capo_acm.types.acm_certificate_export.AcmCertificateExport"]
    """Whether the certificate can be exported. ACM decides whether this value can change. For details, see CertificateOptions in the AWS Certificate Manager API Reference."""
    validation_method: NotRequired[
        "capo_acm.types.acm_validation_method.AcmValidationMethod"
    ]
    """How ACM validates that the certificate's owner controls its domains."""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AcmCertificateOptions) -> dict:
    out: dict = {}
    if "export" in value:
        import capo_acm.types.acm_certificate_export

        out["Export"] = capo_acm.types.acm_certificate_export._serialize_aws_json_1_1(
            value["export"]
        )
    if "validation_method" in value:
        import capo_acm.types.acm_validation_method

        out["ValidationMethod"] = (
            capo_acm.types.acm_validation_method._serialize_aws_json_1_1(
                value["validation_method"]
            )
        )
    return out
