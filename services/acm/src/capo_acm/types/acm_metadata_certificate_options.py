"""Generated from Smithy shape ``com.amazonaws.acm#AcmMetadataCertificateOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_acm.types.acm_metadata_certificate_export
    import capo_acm.types.acm_metadata_validation_method


class AcmMetadataCertificateOptions(TypedDict, closed=True):
    export: NotRequired[
        "capo_acm.types.acm_metadata_certificate_export.AcmMetadataCertificateExport"
    ]
    """ACM Export: whether the certificate can be exported."""
    validation_method: NotRequired[
        "capo_acm.types.acm_metadata_validation_method.AcmMetadataValidationMethod"
    ]
    """ACM ValidationMethod: how domain ownership is validated."""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AcmMetadataCertificateOptions:
    out: AcmMetadataCertificateOptions = {}  # type: ignore[typeddict-item]
    if data.get("Export") is not None:
        import capo_acm.types.acm_metadata_certificate_export

        out["export"] = (
            capo_acm.types.acm_metadata_certificate_export._deserialize_aws_json_1_1(
                data["Export"]
            )
        )
    if data.get("ValidationMethod") is not None:
        import capo_acm.types.acm_metadata_validation_method

        out["validation_method"] = (
            capo_acm.types.acm_metadata_validation_method._deserialize_aws_json_1_1(
                data["ValidationMethod"]
            )
        )
    return out
