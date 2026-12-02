"""Generated from Smithy shape ``com.amazonaws.acm#AcmMetadataCertificate``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_acm.types.acm_certificate_key_pair_origin
    import capo_acm.types.acm_certificate_managed_by
    import capo_acm.types.acm_certificate_status
    import capo_acm.types.acm_certificate_type
    import capo_acm.types.acm_metadata_certificate_options
    import capo_acm.types.acm_metadata_revocation_reason
    import capo_acm.types.acm_renewal_eligibility
    import capo_acm.types.acm_renewal_summary
    import capo_acm.types.acm_update_summary
    import capo_acm.types.certificate_serial_number
    import capo_acm.types.inventory_acme_account_id
    import capo_acm.types.inventory_acme_endpoint_arn
    import capo_acm.types.inventory_certificate_authority_arn
    import capo_acm.types.inventory_domain_name


class AcmMetadataCertificate(TypedDict, closed=True):
    updated_at: "datetime.datetime"
    """When the inventory last read this from ACM, in UTC. This is the inventory's time, not a time ACM reports. The UpdatedAt members of RenewalSummary and UpdateSummary are times ACM reports."""
    domain_name: NotRequired["capo_acm.types.inventory_domain_name.InventoryDomainName"]
    """ACM DomainName: the certificate's primary domain name."""
    serial: NotRequired[
        "capo_acm.types.certificate_serial_number.CertificateSerialNumber"
    ]
    """ACM Serial: the serial number of the certificate the ACM certificate holds."""
    not_after: NotRequired["datetime.datetime"]
    """ACM NotAfter: the end of the validity period of the certificate the ACM certificate holds."""
    status: NotRequired["capo_acm.types.acm_certificate_status.AcmCertificateStatus"]
    """ACM Status: where the certificate is in its lifecycle. Some values might never appear here, because the inventory records only the certificates it tracks."""
    type: NotRequired["capo_acm.types.acm_certificate_type.AcmCertificateType"]
    """ACM Type: how ACM holds the certificate."""
    in_use_by_count: NotRequired["int"]
    """The number of AWS resources in the InUseBy list in ACM for this certificate, when the inventory last read it (see UpdatedAt). For the resources the inventory observed, use ListInventoryUsages. The two can differ."""
    renewal_eligibility: NotRequired[
        "capo_acm.types.acm_renewal_eligibility.AcmRenewalEligibility"
    ]
    """ACM RenewalEligibility: whether ACM can renew the certificate."""
    renewal_summary: NotRequired["capo_acm.types.acm_renewal_summary.AcmRenewalSummary"]
    """ACM RenewalSummary, without its domain validation details. Present only when ACM reports a renewal."""
    options: NotRequired[
        "capo_acm.types.acm_metadata_certificate_options.AcmMetadataCertificateOptions"
    ]
    """ACM Options: the export and validation options."""
    update_summary: NotRequired["capo_acm.types.acm_update_summary.AcmUpdateSummary"]
    """ACM UpdateSummary, without its domain validation details. It is the last requested change to the certificate, such as a new validation method. Present only when ACM reports one."""
    certificate_key_pair_origin: NotRequired[
        "capo_acm.types.acm_certificate_key_pair_origin.AcmCertificateKeyPairOrigin"
    ]
    """ACM CertificateKeyPairOrigin: where the certificate's key pair came from."""
    managed_by: NotRequired[
        "capo_acm.types.acm_certificate_managed_by.AcmCertificateManagedBy"
    ]
    """ACM ManagedBy: the service that manages the certificate. Absent when no service manages it."""
    created_at: NotRequired["datetime.datetime"]
    """ACM CreatedAt: when the certificate was requested from ACM. Absent when ACM did not return it."""
    issued_at: NotRequired["datetime.datetime"]
    """ACM IssuedAt: when ACM issued the certificate. Present only when Type is AMAZON_ISSUED."""
    imported_at: NotRequired["datetime.datetime"]
    """ACM ImportedAt: when the certificate was imported. Present only when Type is IMPORTED."""
    revoked_at: NotRequired["datetime.datetime"]
    """ACM RevokedAt: when the certificate was revoked. Present only when Status is REVOKED."""
    revocation_reason: NotRequired[
        "capo_acm.types.acm_metadata_revocation_reason.AcmMetadataRevocationReason"
    ]
    """ACM RevocationReason. Present only when Status is REVOKED."""
    certificate_authority_arn: NotRequired[
        "capo_acm.types.inventory_certificate_authority_arn.InventoryCertificateAuthorityArn"
    ]
    """ACM CertificateAuthorityArn: the AWS Private Certificate Authority (AWS Private CA) certificate authority that issued the certificate. Present only when Type is PRIVATE."""
    acme_endpoint_arn: NotRequired[
        "capo_acm.types.inventory_acme_endpoint_arn.InventoryAcmeEndpointArn"
    ]
    """The ACME endpoint ARN the certificate was issued through, when ACM issued it through ACME. Absent otherwise."""
    acme_account_id: NotRequired[
        "capo_acm.types.inventory_acme_account_id.InventoryAcmeAccountId"
    ]
    """The ACME account that requested the certificate, when ACM issued it through ACME. Absent otherwise."""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AcmMetadataCertificate) -> dict:
    out: dict = {}
    import capo_acm.types._prelude.timestamp

    out["UpdatedAt"] = capo_acm.types._prelude.timestamp.serialize_aws_json_1_1(
        value["updated_at"]
    )
    if "domain_name" in value:
        out["DomainName"] = value["domain_name"]
    if "serial" in value:
        out["Serial"] = value["serial"]
    if "not_after" in value:
        import capo_acm.types._prelude.timestamp

        out["NotAfter"] = capo_acm.types._prelude.timestamp.serialize_aws_json_1_1(
            value["not_after"]
        )
    if "status" in value:
        import capo_acm.types.acm_certificate_status

        out["Status"] = capo_acm.types.acm_certificate_status.serialize_aws_json_1_1(
            value["status"]
        )
    if "type" in value:
        import capo_acm.types.acm_certificate_type

        out["Type"] = capo_acm.types.acm_certificate_type.serialize_aws_json_1_1(
            value["type"]
        )
    if "in_use_by_count" in value:
        out["InUseByCount"] = value["in_use_by_count"]
    if "renewal_eligibility" in value:
        import capo_acm.types.acm_renewal_eligibility

        out["RenewalEligibility"] = (
            capo_acm.types.acm_renewal_eligibility.serialize_aws_json_1_1(
                value["renewal_eligibility"]
            )
        )
    if "renewal_summary" in value:
        import capo_acm.types.acm_renewal_summary

        out["RenewalSummary"] = (
            capo_acm.types.acm_renewal_summary.serialize_aws_json_1_1(
                value["renewal_summary"]
            )
        )
    if "options" in value:
        import capo_acm.types.acm_metadata_certificate_options

        out["Options"] = (
            capo_acm.types.acm_metadata_certificate_options.serialize_aws_json_1_1(
                value["options"]
            )
        )
    if "update_summary" in value:
        import capo_acm.types.acm_update_summary

        out["UpdateSummary"] = capo_acm.types.acm_update_summary.serialize_aws_json_1_1(
            value["update_summary"]
        )
    if "certificate_key_pair_origin" in value:
        import capo_acm.types.acm_certificate_key_pair_origin

        out["CertificateKeyPairOrigin"] = (
            capo_acm.types.acm_certificate_key_pair_origin.serialize_aws_json_1_1(
                value["certificate_key_pair_origin"]
            )
        )
    if "managed_by" in value:
        import capo_acm.types.acm_certificate_managed_by

        out["ManagedBy"] = (
            capo_acm.types.acm_certificate_managed_by.serialize_aws_json_1_1(
                value["managed_by"]
            )
        )
    if "created_at" in value:
        import capo_acm.types._prelude.timestamp

        out["CreatedAt"] = capo_acm.types._prelude.timestamp.serialize_aws_json_1_1(
            value["created_at"]
        )
    if "issued_at" in value:
        import capo_acm.types._prelude.timestamp

        out["IssuedAt"] = capo_acm.types._prelude.timestamp.serialize_aws_json_1_1(
            value["issued_at"]
        )
    if "imported_at" in value:
        import capo_acm.types._prelude.timestamp

        out["ImportedAt"] = capo_acm.types._prelude.timestamp.serialize_aws_json_1_1(
            value["imported_at"]
        )
    if "revoked_at" in value:
        import capo_acm.types._prelude.timestamp

        out["RevokedAt"] = capo_acm.types._prelude.timestamp.serialize_aws_json_1_1(
            value["revoked_at"]
        )
    if "revocation_reason" in value:
        import capo_acm.types.acm_metadata_revocation_reason

        out["RevocationReason"] = (
            capo_acm.types.acm_metadata_revocation_reason.serialize_aws_json_1_1(
                value["revocation_reason"]
            )
        )
    if "certificate_authority_arn" in value:
        out["CertificateAuthorityArn"] = value["certificate_authority_arn"]
    if "acme_endpoint_arn" in value:
        out["AcmeEndpointArn"] = value["acme_endpoint_arn"]
    if "acme_account_id" in value:
        out["AcmeAccountId"] = value["acme_account_id"]
    return out


def deserialize_aws_json_1_1(data: dict) -> AcmMetadataCertificate:
    out: AcmMetadataCertificate = {}  # type: ignore[typeddict-item]
    if data.get("UpdatedAt") is not None:
        import capo_acm.types._prelude.timestamp

        out["updated_at"] = capo_acm.types._prelude.timestamp.deserialize_aws_json_1_1(
            data["UpdatedAt"]
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("DomainName") is not None:
        out["domain_name"] = data["DomainName"]
    if data.get("Serial") is not None:
        out["serial"] = data["Serial"]
    if data.get("NotAfter") is not None:
        import capo_acm.types._prelude.timestamp

        out["not_after"] = capo_acm.types._prelude.timestamp.deserialize_aws_json_1_1(
            data["NotAfter"]
        )
    if data.get("Status") is not None:
        import capo_acm.types.acm_certificate_status

        out["status"] = capo_acm.types.acm_certificate_status.deserialize_aws_json_1_1(
            data["Status"]
        )
    if data.get("Type") is not None:
        import capo_acm.types.acm_certificate_type

        out["type"] = capo_acm.types.acm_certificate_type.deserialize_aws_json_1_1(
            data["Type"]
        )
    if data.get("InUseByCount") is not None:
        out["in_use_by_count"] = data["InUseByCount"]
    if data.get("RenewalEligibility") is not None:
        import capo_acm.types.acm_renewal_eligibility

        out["renewal_eligibility"] = (
            capo_acm.types.acm_renewal_eligibility.deserialize_aws_json_1_1(
                data["RenewalEligibility"]
            )
        )
    if data.get("RenewalSummary") is not None:
        import capo_acm.types.acm_renewal_summary

        out["renewal_summary"] = (
            capo_acm.types.acm_renewal_summary.deserialize_aws_json_1_1(
                data["RenewalSummary"]
            )
        )
    if data.get("Options") is not None:
        import capo_acm.types.acm_metadata_certificate_options

        out["options"] = (
            capo_acm.types.acm_metadata_certificate_options.deserialize_aws_json_1_1(
                data["Options"]
            )
        )
    if data.get("UpdateSummary") is not None:
        import capo_acm.types.acm_update_summary

        out["update_summary"] = (
            capo_acm.types.acm_update_summary.deserialize_aws_json_1_1(
                data["UpdateSummary"]
            )
        )
    if data.get("CertificateKeyPairOrigin") is not None:
        import capo_acm.types.acm_certificate_key_pair_origin

        out["certificate_key_pair_origin"] = (
            capo_acm.types.acm_certificate_key_pair_origin.deserialize_aws_json_1_1(
                data["CertificateKeyPairOrigin"]
            )
        )
    if data.get("ManagedBy") is not None:
        import capo_acm.types.acm_certificate_managed_by

        out["managed_by"] = (
            capo_acm.types.acm_certificate_managed_by.deserialize_aws_json_1_1(
                data["ManagedBy"]
            )
        )
    if data.get("CreatedAt") is not None:
        import capo_acm.types._prelude.timestamp

        out["created_at"] = capo_acm.types._prelude.timestamp.deserialize_aws_json_1_1(
            data["CreatedAt"]
        )
    if data.get("IssuedAt") is not None:
        import capo_acm.types._prelude.timestamp

        out["issued_at"] = capo_acm.types._prelude.timestamp.deserialize_aws_json_1_1(
            data["IssuedAt"]
        )
    if data.get("ImportedAt") is not None:
        import capo_acm.types._prelude.timestamp

        out["imported_at"] = capo_acm.types._prelude.timestamp.deserialize_aws_json_1_1(
            data["ImportedAt"]
        )
    if data.get("RevokedAt") is not None:
        import capo_acm.types._prelude.timestamp

        out["revoked_at"] = capo_acm.types._prelude.timestamp.deserialize_aws_json_1_1(
            data["RevokedAt"]
        )
    if data.get("RevocationReason") is not None:
        import capo_acm.types.acm_metadata_revocation_reason

        out["revocation_reason"] = (
            capo_acm.types.acm_metadata_revocation_reason.deserialize_aws_json_1_1(
                data["RevocationReason"]
            )
        )
    if data.get("CertificateAuthorityArn") is not None:
        out["certificate_authority_arn"] = data["CertificateAuthorityArn"]
    if data.get("AcmeEndpointArn") is not None:
        out["acme_endpoint_arn"] = data["AcmeEndpointArn"]
    if data.get("AcmeAccountId") is not None:
        out["acme_account_id"] = data["AcmeAccountId"]
    return out
