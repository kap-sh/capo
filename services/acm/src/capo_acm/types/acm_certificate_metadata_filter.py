"""Generated from Smithy shape ``com.amazonaws.acm#AcmCertificateMetadataFilter``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_acm.errors import SerializationError
from capo_acm.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_acm.types.acme_account_id
    import capo_acm.types.arn
    import capo_acm.types.certificate_export
    import capo_acm.types.certificate_key_pair_origin
    import capo_acm.types.certificate_managed_by
    import capo_acm.types.certificate_status
    import capo_acm.types.certificate_type
    import capo_acm.types.nullable_boolean
    import capo_acm.types.renewal_status
    import capo_acm.types.root_hierarchy_type
    import capo_acm.types.validation_method


class AcmCertificateMetadataFilterStatusMember(TypedDict, closed=True):
    Status: "capo_acm.types.certificate_status.CertificateStatus"


class AcmCertificateMetadataFilterRenewalStatusMember(TypedDict, closed=True):
    RenewalStatus: "capo_acm.types.renewal_status.RenewalStatus"


class AcmCertificateMetadataFilterTypeMember(TypedDict, closed=True):
    Type: "capo_acm.types.certificate_type.CertificateType"


class AcmCertificateMetadataFilterInUseMember(TypedDict, closed=True):
    InUse: "capo_acm.types.nullable_boolean.NullableBoolean"


class AcmCertificateMetadataFilterExportedMember(TypedDict, closed=True):
    Exported: "capo_acm.types.nullable_boolean.NullableBoolean"


class AcmCertificateMetadataFilterExportOptionMember(TypedDict, closed=True):
    ExportOption: "capo_acm.types.certificate_export.CertificateExport"


class AcmCertificateMetadataFilterManagedByMember(TypedDict, closed=True):
    ManagedBy: "capo_acm.types.certificate_managed_by.CertificateManagedBy"


class AcmCertificateMetadataFilterValidationMethodMember(TypedDict, closed=True):
    ValidationMethod: "capo_acm.types.validation_method.ValidationMethod"


class AcmCertificateMetadataFilterCertificateKeyPairOriginMember(
    TypedDict, closed=True
):
    CertificateKeyPairOrigin: (
        "capo_acm.types.certificate_key_pair_origin.CertificateKeyPairOrigin"
    )


class AcmCertificateMetadataFilterAcmeEndpointArnMember(TypedDict, closed=True):
    AcmeEndpointArn: "capo_acm.types.arn.Arn"


class AcmCertificateMetadataFilterAcmeAccountIdMember(TypedDict, closed=True):
    AcmeAccountId: "capo_acm.types.acme_account_id.AcmeAccountId"


class AcmCertificateMetadataFilterRootHierarchyTypeMember(TypedDict, closed=True):
    RootHierarchyType: "capo_acm.types.root_hierarchy_type.RootHierarchyType"


AcmCertificateMetadataFilter: TypeAlias = (
    AcmCertificateMetadataFilterStatusMember
    | AcmCertificateMetadataFilterRenewalStatusMember
    | AcmCertificateMetadataFilterTypeMember
    | AcmCertificateMetadataFilterInUseMember
    | AcmCertificateMetadataFilterExportedMember
    | AcmCertificateMetadataFilterExportOptionMember
    | AcmCertificateMetadataFilterManagedByMember
    | AcmCertificateMetadataFilterValidationMethodMember
    | AcmCertificateMetadataFilterCertificateKeyPairOriginMember
    | AcmCertificateMetadataFilterAcmeEndpointArnMember
    | AcmCertificateMetadataFilterAcmeAccountIdMember
    | AcmCertificateMetadataFilterRootHierarchyTypeMember
    | UnknownUnionMember
)


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AcmCertificateMetadataFilter) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"AcmCertificateMetadataFilter: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "Status" in value:
        import capo_acm.types.certificate_status

        return {
            "Status": capo_acm.types.certificate_status._serialize_aws_json_1_1(
                value["Status"]
            )
        }
    elif "RenewalStatus" in value:
        import capo_acm.types.renewal_status

        return {
            "RenewalStatus": capo_acm.types.renewal_status._serialize_aws_json_1_1(
                value["RenewalStatus"]
            )
        }
    elif "Type" in value:
        import capo_acm.types.certificate_type

        return {
            "Type": capo_acm.types.certificate_type._serialize_aws_json_1_1(
                value["Type"]
            )
        }
    elif "InUse" in value:
        return {"InUse": value["InUse"]}
    elif "Exported" in value:
        return {"Exported": value["Exported"]}
    elif "ExportOption" in value:
        import capo_acm.types.certificate_export

        return {
            "ExportOption": capo_acm.types.certificate_export._serialize_aws_json_1_1(
                value["ExportOption"]
            )
        }
    elif "ManagedBy" in value:
        import capo_acm.types.certificate_managed_by

        return {
            "ManagedBy": capo_acm.types.certificate_managed_by._serialize_aws_json_1_1(
                value["ManagedBy"]
            )
        }
    elif "ValidationMethod" in value:
        import capo_acm.types.validation_method

        return {
            "ValidationMethod": capo_acm.types.validation_method._serialize_aws_json_1_1(
                value["ValidationMethod"]
            )
        }
    elif "CertificateKeyPairOrigin" in value:
        import capo_acm.types.certificate_key_pair_origin

        return {
            "CertificateKeyPairOrigin": capo_acm.types.certificate_key_pair_origin._serialize_aws_json_1_1(
                value["CertificateKeyPairOrigin"]
            )
        }
    elif "AcmeEndpointArn" in value:
        return {"AcmeEndpointArn": value["AcmeEndpointArn"]}
    elif "AcmeAccountId" in value:
        return {"AcmeAccountId": value["AcmeAccountId"]}
    elif "RootHierarchyType" in value:
        import capo_acm.types.root_hierarchy_type

        return {
            "RootHierarchyType": capo_acm.types.root_hierarchy_type._serialize_aws_json_1_1(
                value["RootHierarchyType"]
            )
        }
    else:
        raise SerializationError("AcmCertificateMetadataFilter: no variant present")
