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
def serialize_aws_json_1_1(value: AcmMetadataCertificateOptions) -> dict:
    out: dict = {}
    if "export" in value:
        import capo_acm.types.acm_metadata_certificate_export

        out["Export"] = (
            capo_acm.types.acm_metadata_certificate_export.serialize_aws_json_1_1(
                value["export"]
            )
        )
    if "validation_method" in value:
        import capo_acm.types.acm_metadata_validation_method

        out["ValidationMethod"] = (
            capo_acm.types.acm_metadata_validation_method.serialize_aws_json_1_1(
                value["validation_method"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> AcmMetadataCertificateOptions:
    out: AcmMetadataCertificateOptions = {}  # type: ignore[typeddict-item]
    if data.get("Export") is not None:
        import capo_acm.types.acm_metadata_certificate_export

        out["export"] = (
            capo_acm.types.acm_metadata_certificate_export.deserialize_aws_json_1_1(
                data["Export"]
            )
        )
    if data.get("ValidationMethod") is not None:
        import capo_acm.types.acm_metadata_validation_method

        out["validation_method"] = (
            capo_acm.types.acm_metadata_validation_method.deserialize_aws_json_1_1(
                data["ValidationMethod"]
            )
        )
    return out
