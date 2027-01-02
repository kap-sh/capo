"""Generated from Smithy shape ``com.amazonaws.acm#AcmCertificateMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_acm.types.acme_account_id
    import capo_acm.types.arn
    import capo_acm.types.certificate_export
    import capo_acm.types.certificate_key_pair_origin
    import capo_acm.types.certificate_managed_by
    import capo_acm.types.certificate_status
    import capo_acm.types.certificate_type
    import capo_acm.types.certificate_usage
    import capo_acm.types.nullable_boolean
    import capo_acm.types.renewal_eligibility
    import capo_acm.types.renewal_status
    import capo_acm.types.root_hierarchy_type
    import capo_acm.types.t_stamp
    import capo_acm.types.validation_method


class AcmCertificateMetadata(TypedDict, closed=True):
    created_at: NotRequired["capo_acm.types.t_stamp.TStamp"]
    """<p>The time at which the certificate was requested.</p>"""
    exported: NotRequired["capo_acm.types.nullable_boolean.NullableBoolean"]
    """<p>Indicates whether the certificate has been exported.</p>"""
    imported_at: NotRequired["capo_acm.types.t_stamp.TStamp"]
    """<p>The date and time when the certificate was imported. This value exists only when the certificate type is <code>IMPORTED</code>. </p>"""
    in_use: NotRequired["capo_acm.types.nullable_boolean.NullableBoolean"]
    """<p>Indicates whether the certificate is currently in use by an Amazon Web Services service.</p>"""
    issued_at: NotRequired["capo_acm.types.t_stamp.TStamp"]
    """<p>The time at which the certificate was issued. This value exists only when the certificate type is <code>AMAZON_ISSUED</code>. </p>"""
    renewal_eligibility: NotRequired[
        "capo_acm.types.renewal_eligibility.RenewalEligibility"
    ]
    """<p>Specifies whether the certificate is eligible for renewal. At this time, only exported private certificates can be renewed with the <a>RenewCertificate</a> command.</p>"""
    revoked_at: NotRequired["capo_acm.types.t_stamp.TStamp"]
    """<p>The time at which the certificate was revoked. This value exists only when the certificate status is <code>REVOKED</code>. </p>"""
    status: NotRequired["capo_acm.types.certificate_status.CertificateStatus"]
    """<p>The status of the certificate.</p> <p>A certificate enters status PENDING_VALIDATION upon being requested, unless it fails for any of the reasons given in the troubleshooting topic <a href="https://docs.aws.amazon.com/acm/latest/userguide/troubleshooting-failed.html">Certificate request fails</a>. ACM makes repeated attempts to validate a certificate for 72 hours and then times out. If a certificate shows status FAILED or VALIDATION_TIMED_OUT, delete the request, correct the issue with <a href="https://docs.aws.amazon.com/acm/latest/userguide/dns-validation.html">DNS validation</a> or <a href="https://docs.aws.amazon.com/acm/latest/userguide/email-validation.html">Email validation</a>, and try again. If validation succeeds, the certificate enters status ISSUED. </p>"""
    renewal_status: NotRequired["capo_acm.types.renewal_status.RenewalStatus"]
    """<p>The renewal status of the certificate.</p>"""
    type: NotRequired["capo_acm.types.certificate_type.CertificateType"]
    """<p>The source of the certificate. For certificates provided by ACM, this value is <code>AMAZON_ISSUED</code>. For certificates that you imported with <a>ImportCertificate</a>, this value is <code>IMPORTED</code>. ACM does not provide <a href="https://docs.aws.amazon.com/acm/latest/userguide/acm-renewal.html">managed renewal</a> for imported certificates. For more information about the differences between certificates that you import and those that ACM provides, see <a href="https://docs.aws.amazon.com/acm/latest/userguide/import-certificate.html">Importing Certificates</a> in the <i>Certificate Manager User Guide</i>. </p>"""
    export_option: NotRequired["capo_acm.types.certificate_export.CertificateExport"]
    """<p>Indicates whether the certificate can be exported.</p>"""
    managed_by: NotRequired[
        "capo_acm.types.certificate_managed_by.CertificateManagedBy"
    ]
    """<p>Identifies the Amazon Web Services service that manages the certificate issued by ACM.</p>"""
    validation_method: NotRequired["capo_acm.types.validation_method.ValidationMethod"]
    """<p>Specifies the domain validation method.</p>"""
    certificate_key_pair_origin: NotRequired[
        "capo_acm.types.certificate_key_pair_origin.CertificateKeyPairOrigin"
    ]
    """<p>The origin of the certificate's key pair.</p>"""
    acme_endpoint_arn: NotRequired["capo_acm.types.arn.Arn"]
    """<p>The ARN of the ACME endpoint used to issue the certificate.</p>"""
    acme_account_id: NotRequired["capo_acm.types.acme_account_id.AcmeAccountId"]
    """<p>The ACME account identifier associated with the certificate.</p>"""
    certificate_usage: NotRequired["capo_acm.types.certificate_usage.CertificateUsage"]
    """<p>The Extended Key Usage profile of the certificate. This value exists only for Amazon N2 certificates. If <code>CertificateUsage</code> was omitted from the request, this value is <code>CLIENT_AND_SERVER_AUTH</code>.</p>"""
    root_hierarchy_type: NotRequired[
        "capo_acm.types.root_hierarchy_type.RootHierarchyType"
    ]
    """<p>The root hierarchy from which the certificate was issued. This value exists only for Amazon N2 certificates, which have a <code>Type</code> of <code>AMAZON_ISSUED</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AcmCertificateMetadata:
    out: AcmCertificateMetadata = {}  # type: ignore[typeddict-item]
    if data.get("CreatedAt") is not None:
        import capo_acm.types.t_stamp

        out["created_at"] = capo_acm.types.t_stamp._deserialize_aws_json_1_1(
            data["CreatedAt"]
        )
    if data.get("Exported") is not None:
        out["exported"] = data["Exported"]
    if data.get("ImportedAt") is not None:
        import capo_acm.types.t_stamp

        out["imported_at"] = capo_acm.types.t_stamp._deserialize_aws_json_1_1(
            data["ImportedAt"]
        )
    if data.get("InUse") is not None:
        out["in_use"] = data["InUse"]
    if data.get("IssuedAt") is not None:
        import capo_acm.types.t_stamp

        out["issued_at"] = capo_acm.types.t_stamp._deserialize_aws_json_1_1(
            data["IssuedAt"]
        )
    if data.get("RenewalEligibility") is not None:
        import capo_acm.types.renewal_eligibility

        out["renewal_eligibility"] = (
            capo_acm.types.renewal_eligibility._deserialize_aws_json_1_1(
                data["RenewalEligibility"]
            )
        )
    if data.get("RevokedAt") is not None:
        import capo_acm.types.t_stamp

        out["revoked_at"] = capo_acm.types.t_stamp._deserialize_aws_json_1_1(
            data["RevokedAt"]
        )
    if data.get("Status") is not None:
        import capo_acm.types.certificate_status

        out["status"] = capo_acm.types.certificate_status._deserialize_aws_json_1_1(
            data["Status"]
        )
    if data.get("RenewalStatus") is not None:
        import capo_acm.types.renewal_status

        out["renewal_status"] = capo_acm.types.renewal_status._deserialize_aws_json_1_1(
            data["RenewalStatus"]
        )
    if data.get("Type") is not None:
        import capo_acm.types.certificate_type

        out["type"] = capo_acm.types.certificate_type._deserialize_aws_json_1_1(
            data["Type"]
        )
    if data.get("ExportOption") is not None:
        import capo_acm.types.certificate_export

        out["export_option"] = (
            capo_acm.types.certificate_export._deserialize_aws_json_1_1(
                data["ExportOption"]
            )
        )
    if data.get("ManagedBy") is not None:
        import capo_acm.types.certificate_managed_by

        out["managed_by"] = (
            capo_acm.types.certificate_managed_by._deserialize_aws_json_1_1(
                data["ManagedBy"]
            )
        )
    if data.get("ValidationMethod") is not None:
        import capo_acm.types.validation_method

        out["validation_method"] = (
            capo_acm.types.validation_method._deserialize_aws_json_1_1(
                data["ValidationMethod"]
            )
        )
    if data.get("CertificateKeyPairOrigin") is not None:
        import capo_acm.types.certificate_key_pair_origin

        out["certificate_key_pair_origin"] = (
            capo_acm.types.certificate_key_pair_origin._deserialize_aws_json_1_1(
                data["CertificateKeyPairOrigin"]
            )
        )
    if data.get("AcmeEndpointArn") is not None:
        out["acme_endpoint_arn"] = data["AcmeEndpointArn"]
    if data.get("AcmeAccountId") is not None:
        out["acme_account_id"] = data["AcmeAccountId"]
    if data.get("CertificateUsage") is not None:
        import capo_acm.types.certificate_usage

        out["certificate_usage"] = (
            capo_acm.types.certificate_usage._deserialize_aws_json_1_1(
                data["CertificateUsage"]
            )
        )
    if data.get("RootHierarchyType") is not None:
        import capo_acm.types.root_hierarchy_type

        out["root_hierarchy_type"] = (
            capo_acm.types.root_hierarchy_type._deserialize_aws_json_1_1(
                data["RootHierarchyType"]
            )
        )
    return out
