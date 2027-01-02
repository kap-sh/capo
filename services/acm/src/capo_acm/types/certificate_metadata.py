"""Generated from Smithy shape ``com.amazonaws.acm#CertificateMetadata``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_acm.errors import DeserializationError
from capo_acm.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_acm.types.acm_certificate_metadata


class CertificateMetadataAcmCertificateMetadataMember(TypedDict, closed=True):
    AcmCertificateMetadata: (
        "capo_acm.types.acm_certificate_metadata.AcmCertificateMetadata"
    )


CertificateMetadata: TypeAlias = (
    CertificateMetadataAcmCertificateMetadataMember | UnknownUnionMember
)


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CertificateMetadata:
    if data.get("AcmCertificateMetadata") is not None:
        import capo_acm.types.acm_certificate_metadata

        return {
            "AcmCertificateMetadata": capo_acm.types.acm_certificate_metadata._deserialize_aws_json_1_1(
                data["AcmCertificateMetadata"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("CertificateMetadata: no recognized variant key")
