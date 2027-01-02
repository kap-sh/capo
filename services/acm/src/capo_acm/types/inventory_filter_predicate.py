"""Generated from Smithy shape ``com.amazonaws.acm#InventoryFilterPredicate``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_acm.errors import SerializationError
from capo_acm.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_acm.types.acm_certificate_arn_predicate
    import capo_acm.types.certificate_health_severity
    import capo_acm.types.content_hash_identifier
    import capo_acm.types.domain_predicate
    import capo_acm.types.inventory_account_id
    import capo_acm.types.inventory_issuer_dn
    import capo_acm.types.inventory_key_algorithm
    import capo_acm.types.inventory_region
    import capo_acm.types.inventory_signature_algorithm
    import capo_acm.types.inventory_time_range
    import capo_acm.types.inventory_usage_status
    import capo_acm.types.issuance_type
    import capo_acm.types.material_type
    import capo_acm.types.private_ca_certificate_arn
    import capo_acm.types.private_ca_certificate_authority_arn_predicate
    import capo_acm.types.related_resource_type


class InventoryFilterPredicateIdentifierMember(TypedDict, closed=True):
    Identifier: "capo_acm.types.content_hash_identifier.ContentHashIdentifier"


class InventoryFilterPredicateMaterialTypeMember(TypedDict, closed=True):
    MaterialType: "capo_acm.types.material_type.MaterialType"


class InventoryFilterPredicateAccountIdMember(TypedDict, closed=True):
    AccountId: "capo_acm.types.inventory_account_id.InventoryAccountId"


class InventoryFilterPredicateRegionMember(TypedDict, closed=True):
    Region: "capo_acm.types.inventory_region.InventoryRegion"


class InventoryFilterPredicateIssuanceTypeMember(TypedDict, closed=True):
    IssuanceType: "capo_acm.types.issuance_type.IssuanceType"


class InventoryFilterPredicateKeyAlgorithmMember(TypedDict, closed=True):
    KeyAlgorithm: "capo_acm.types.inventory_key_algorithm.InventoryKeyAlgorithm"


class InventoryFilterPredicateUsageStatusMember(TypedDict, closed=True):
    UsageStatus: "capo_acm.types.inventory_usage_status.InventoryUsageStatus"


class InventoryFilterPredicateIssuerMember(TypedDict, closed=True):
    Issuer: "capo_acm.types.inventory_issuer_dn.InventoryIssuerDn"


class InventoryFilterPredicateDomainMember(TypedDict, closed=True):
    Domain: "capo_acm.types.domain_predicate.DomainPredicate"


class InventoryFilterPredicateNotAfterMember(TypedDict, closed=True):
    NotAfter: "capo_acm.types.inventory_time_range.InventoryTimeRange"


class InventoryFilterPredicateRelatedResourceTypeMember(TypedDict, closed=True):
    RelatedResourceType: "capo_acm.types.related_resource_type.RelatedResourceType"


class InventoryFilterPredicateHighestFindingSeverityMember(TypedDict, closed=True):
    HighestFindingSeverity: (
        "capo_acm.types.certificate_health_severity.CertificateHealthSeverity"
    )


class InventoryFilterPredicateAcmCertificateArnMember(TypedDict, closed=True):
    AcmCertificateArn: (
        "capo_acm.types.acm_certificate_arn_predicate.AcmCertificateArnPredicate"
    )


class InventoryFilterPredicatePcaCertificateArnMember(TypedDict, closed=True):
    PcaCertificateArn: (
        "capo_acm.types.private_ca_certificate_arn.PrivateCaCertificateArn"
    )


class InventoryFilterPredicatePcaCertificateAuthorityArnMember(TypedDict, closed=True):
    PcaCertificateAuthorityArn: "capo_acm.types.private_ca_certificate_authority_arn_predicate.PrivateCaCertificateAuthorityArnPredicate"


class InventoryFilterPredicateIssuerWordsMember(TypedDict, closed=True):
    IssuerWords: "capo_acm.types.inventory_issuer_dn.InventoryIssuerDn"


class InventoryFilterPredicateSignatureAlgorithmMember(TypedDict, closed=True):
    SignatureAlgorithm: (
        "capo_acm.types.inventory_signature_algorithm.InventorySignatureAlgorithm"
    )


InventoryFilterPredicate: TypeAlias = (
    InventoryFilterPredicateIdentifierMember
    | InventoryFilterPredicateMaterialTypeMember
    | InventoryFilterPredicateAccountIdMember
    | InventoryFilterPredicateRegionMember
    | InventoryFilterPredicateIssuanceTypeMember
    | InventoryFilterPredicateKeyAlgorithmMember
    | InventoryFilterPredicateUsageStatusMember
    | InventoryFilterPredicateIssuerMember
    | InventoryFilterPredicateDomainMember
    | InventoryFilterPredicateNotAfterMember
    | InventoryFilterPredicateRelatedResourceTypeMember
    | InventoryFilterPredicateHighestFindingSeverityMember
    | InventoryFilterPredicateAcmCertificateArnMember
    | InventoryFilterPredicatePcaCertificateArnMember
    | InventoryFilterPredicatePcaCertificateAuthorityArnMember
    | InventoryFilterPredicateIssuerWordsMember
    | InventoryFilterPredicateSignatureAlgorithmMember
    | UnknownUnionMember
)


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InventoryFilterPredicate) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"InventoryFilterPredicate: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "Identifier" in value:
        return {"Identifier": value["Identifier"]}
    elif "MaterialType" in value:
        import capo_acm.types.material_type

        return {
            "MaterialType": capo_acm.types.material_type._serialize_aws_json_1_1(
                value["MaterialType"]
            )
        }
    elif "AccountId" in value:
        return {"AccountId": value["AccountId"]}
    elif "Region" in value:
        return {"Region": value["Region"]}
    elif "IssuanceType" in value:
        import capo_acm.types.issuance_type

        return {
            "IssuanceType": capo_acm.types.issuance_type._serialize_aws_json_1_1(
                value["IssuanceType"]
            )
        }
    elif "KeyAlgorithm" in value:
        import capo_acm.types.inventory_key_algorithm

        return {
            "KeyAlgorithm": capo_acm.types.inventory_key_algorithm._serialize_aws_json_1_1(
                value["KeyAlgorithm"]
            )
        }
    elif "UsageStatus" in value:
        import capo_acm.types.inventory_usage_status

        return {
            "UsageStatus": capo_acm.types.inventory_usage_status._serialize_aws_json_1_1(
                value["UsageStatus"]
            )
        }
    elif "Issuer" in value:
        return {"Issuer": value["Issuer"]}
    elif "Domain" in value:
        import capo_acm.types.domain_predicate

        return {
            "Domain": capo_acm.types.domain_predicate._serialize_aws_json_1_1(
                value["Domain"]
            )
        }
    elif "NotAfter" in value:
        import capo_acm.types.inventory_time_range

        return {
            "NotAfter": capo_acm.types.inventory_time_range._serialize_aws_json_1_1(
                value["NotAfter"]
            )
        }
    elif "RelatedResourceType" in value:
        import capo_acm.types.related_resource_type

        return {
            "RelatedResourceType": capo_acm.types.related_resource_type._serialize_aws_json_1_1(
                value["RelatedResourceType"]
            )
        }
    elif "HighestFindingSeverity" in value:
        import capo_acm.types.certificate_health_severity

        return {
            "HighestFindingSeverity": capo_acm.types.certificate_health_severity._serialize_aws_json_1_1(
                value["HighestFindingSeverity"]
            )
        }
    elif "AcmCertificateArn" in value:
        import capo_acm.types.acm_certificate_arn_predicate

        return {
            "AcmCertificateArn": capo_acm.types.acm_certificate_arn_predicate._serialize_aws_json_1_1(
                value["AcmCertificateArn"]
            )
        }
    elif "PcaCertificateArn" in value:
        return {"PcaCertificateArn": value["PcaCertificateArn"]}
    elif "PcaCertificateAuthorityArn" in value:
        import capo_acm.types.private_ca_certificate_authority_arn_predicate

        return {
            "PcaCertificateAuthorityArn": capo_acm.types.private_ca_certificate_authority_arn_predicate._serialize_aws_json_1_1(
                value["PcaCertificateAuthorityArn"]
            )
        }
    elif "IssuerWords" in value:
        return {"IssuerWords": value["IssuerWords"]}
    elif "SignatureAlgorithm" in value:
        return {"SignatureAlgorithm": value["SignatureAlgorithm"]}
    else:
        raise SerializationError("InventoryFilterPredicate: no variant present")
