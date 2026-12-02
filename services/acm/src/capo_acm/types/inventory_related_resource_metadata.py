"""Generated from Smithy shape ``com.amazonaws.acm#InventoryRelatedResourceMetadata``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_acm.errors import DeserializationError, SerializationError
from capo_acm.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_acm.types.acm_metadata_certificate
    import capo_acm.types.private_ca_metadata_certificate_authority


class InventoryRelatedResourceMetadataAcmCertificateMember(TypedDict, closed=True):
    AcmCertificate: "capo_acm.types.acm_metadata_certificate.AcmMetadataCertificate"


class InventoryRelatedResourceMetadataPcaCertificateAuthorityMember(
    TypedDict, closed=True
):
    PcaCertificateAuthority: "capo_acm.types.private_ca_metadata_certificate_authority.PrivateCaMetadataCertificateAuthority"


InventoryRelatedResourceMetadata: TypeAlias = (
    InventoryRelatedResourceMetadataAcmCertificateMember
    | InventoryRelatedResourceMetadataPcaCertificateAuthorityMember
    | UnknownUnionMember
)


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: InventoryRelatedResourceMetadata) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"InventoryRelatedResourceMetadata: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "AcmCertificate" in value:
        import capo_acm.types.acm_metadata_certificate

        return {
            "AcmCertificate": capo_acm.types.acm_metadata_certificate.serialize_aws_json_1_1(
                value["AcmCertificate"]
            )
        }
    elif "PcaCertificateAuthority" in value:
        import capo_acm.types.private_ca_metadata_certificate_authority

        return {
            "PcaCertificateAuthority": capo_acm.types.private_ca_metadata_certificate_authority.serialize_aws_json_1_1(
                value["PcaCertificateAuthority"]
            )
        }
    else:
        raise SerializationError("InventoryRelatedResourceMetadata: no variant present")


def deserialize_aws_json_1_1(data: dict) -> InventoryRelatedResourceMetadata:
    if data.get("AcmCertificate") is not None:
        import capo_acm.types.acm_metadata_certificate

        return {
            "AcmCertificate": capo_acm.types.acm_metadata_certificate.deserialize_aws_json_1_1(
                data["AcmCertificate"]
            )
        }
    elif data.get("PcaCertificateAuthority") is not None:
        import capo_acm.types.private_ca_metadata_certificate_authority

        return {
            "PcaCertificateAuthority": capo_acm.types.private_ca_metadata_certificate_authority.deserialize_aws_json_1_1(
                data["PcaCertificateAuthority"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "InventoryRelatedResourceMetadata: no recognized variant key"
        )
