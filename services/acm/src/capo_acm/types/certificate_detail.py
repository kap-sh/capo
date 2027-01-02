"""Generated from Smithy shape ``com.amazonaws.acm#CertificateDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_acm.types.acme_account_id
    import capo_acm.types.arn
    import capo_acm.types.certificate_key_pair_origin
    import capo_acm.types.certificate_managed_by
    import capo_acm.types.certificate_options
    import capo_acm.types.certificate_status
    import capo_acm.types.certificate_type
    import capo_acm.types.certificate_usage
    import capo_acm.types.domain_list
    import capo_acm.types.domain_name_string
    import capo_acm.types.domain_validation_list
    import capo_acm.types.extended_key_usage_list
    import capo_acm.types.failure_reason
    import capo_acm.types.in_use_list
    import capo_acm.types.key_algorithm
    import capo_acm.types.key_usage_list
    import capo_acm.types.renewal_eligibility
    import capo_acm.types.renewal_summary
    import capo_acm.types.revocation_reason
    import capo_acm.types.root_hierarchy_type
    import capo_acm.types.string
    import capo_acm.types.t_stamp
    import capo_acm.types.update_summary


class CertificateDetail(TypedDict, closed=True):
    certificate_arn: NotRequired["capo_acm.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the certificate. For more information about ARNs, see <a href="https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html">Amazon Resource Names (ARNs)</a> in the <i>Amazon Web Services General Reference</i>.</p>"""
    domain_name: NotRequired["capo_acm.types.domain_name_string.DomainNameString"]
    """<p>The fully qualified domain name for the certificate, such as www.example.com or example.com.</p>"""
    subject_alternative_names: NotRequired["capo_acm.types.domain_list.DomainList"]
    """<p>One or more domain names (subject alternative names) included in the certificate. This list contains the domain names that are bound to the public key that is contained in the certificate. The subject alternative names include the canonical domain name (CN) of the certificate and additional domain names that can be used to connect to the website. </p>"""
    managed_by: NotRequired[
        "capo_acm.types.certificate_managed_by.CertificateManagedBy"
    ]
    """<p>Identifies the Amazon Web Services service that manages the certificate issued by ACM.</p>"""
    domain_validation_options: NotRequired[
        "capo_acm.types.domain_validation_list.DomainValidationList"
    ]
    """<p>Contains information about the initial validation of each domain name that occurs as a result of the <a>RequestCertificate</a> request. This field exists only when the certificate type is <code>AMAZON_ISSUED</code>. </p>"""
    serial: NotRequired["capo_acm.types.string.String"]
    """<p>The serial number of the certificate.</p>"""
    subject: NotRequired["capo_acm.types.string.String"]
    """<p>The name of the entity that is associated with the public key contained in the certificate.</p>"""
    issuer: NotRequired["capo_acm.types.string.String"]
    """<p>The name of the certificate authority that issued and signed the certificate.</p>"""
    created_at: NotRequired["capo_acm.types.t_stamp.TStamp"]
    """<p>The time at which the certificate was requested.</p>"""
    issued_at: NotRequired["capo_acm.types.t_stamp.TStamp"]
    """<p>The time at which the certificate was issued. This value exists only when the certificate type is <code>AMAZON_ISSUED</code>. </p>"""
    imported_at: NotRequired["capo_acm.types.t_stamp.TStamp"]
    """<p>The date and time when the certificate was imported. This value exists only when the certificate type is <code>IMPORTED</code>. </p>"""
    status: NotRequired["capo_acm.types.certificate_status.CertificateStatus"]
    """<p>The status of the certificate.</p> <p>A certificate enters status PENDING_VALIDATION upon being requested, unless it fails for any of the reasons given in the troubleshooting topic <a href="https://docs.aws.amazon.com/acm/latest/userguide/troubleshooting-failed.html">Certificate request fails</a>. ACM makes repeated attempts to validate a certificate for 72 hours and then times out. If a certificate shows status FAILED or VALIDATION_TIMED_OUT, delete the request, correct the issue with <a href="https://docs.aws.amazon.com/acm/latest/userguide/dns-validation.html">DNS validation</a> or <a href="https://docs.aws.amazon.com/acm/latest/userguide/email-validation.html">Email validation</a>, and try again. If validation succeeds, the certificate enters status ISSUED. </p>"""
    revoked_at: NotRequired["capo_acm.types.t_stamp.TStamp"]
    """<p>The time at which the certificate was revoked. This value exists only when the certificate status is <code>REVOKED</code>. </p>"""
    revocation_reason: NotRequired["capo_acm.types.revocation_reason.RevocationReason"]
    """<p>The reason the certificate was revoked. This value exists only when the certificate status is <code>REVOKED</code>. </p>"""
    not_before: NotRequired["capo_acm.types.t_stamp.TStamp"]
    """<p>The time before which the certificate is not valid.</p>"""
    not_after: NotRequired["capo_acm.types.t_stamp.TStamp"]
    """<p>The time after which the certificate is not valid.</p>"""
    key_algorithm: NotRequired["capo_acm.types.key_algorithm.KeyAlgorithm"]
    """<p>The algorithm that was used to generate the public-private key pair.</p>"""
    signature_algorithm: NotRequired["capo_acm.types.string.String"]
    """<p>The algorithm that was used to sign the certificate.</p>"""
    in_use_by: NotRequired["capo_acm.types.in_use_list.InUseList"]
    """<p>A list of ARNs for the Amazon Web Services resources that are using the certificate. A certificate can be used by multiple Amazon Web Services resources. </p>"""
    failure_reason: NotRequired["capo_acm.types.failure_reason.FailureReason"]
    """<p>The reason the certificate request failed. This value exists only when the certificate status is <code>FAILED</code>. For more information, see <a href="https://docs.aws.amazon.com/acm/latest/userguide/troubleshooting.html#troubleshooting-failed">Certificate Request Failed</a> in the <i>Certificate Manager User Guide</i>. </p>"""
    type: NotRequired["capo_acm.types.certificate_type.CertificateType"]
    """<p>The source of the certificate. For certificates provided by ACM, this value is <code>AMAZON_ISSUED</code>. For certificates that you imported with <a>ImportCertificate</a>, this value is <code>IMPORTED</code>. ACM does not provide <a href="https://docs.aws.amazon.com/acm/latest/userguide/acm-renewal.html">managed renewal</a> for imported certificates. For more information about the differences between certificates that you import and those that ACM provides, see <a href="https://docs.aws.amazon.com/acm/latest/userguide/import-certificate.html">Importing Certificates</a> in the <i>Certificate Manager User Guide</i>. </p>"""
    renewal_summary: NotRequired["capo_acm.types.renewal_summary.RenewalSummary"]
    """<p>Contains information about the status of ACM's <a href="https://docs.aws.amazon.com/acm/latest/userguide/acm-renewal.html">managed renewal</a> for the certificate. This field exists only when the certificate type is <code>AMAZON_ISSUED</code>.</p>"""
    key_usages: NotRequired["capo_acm.types.key_usage_list.KeyUsageList"]
    """<p>A list of Key Usage X.509 v3 extension objects. Each object is a string value that identifies the purpose of the public key contained in the certificate. Possible extension values include DIGITAL_SIGNATURE, KEY_ENCHIPHERMENT, NON_REPUDIATION, and more.</p>"""
    extended_key_usages: NotRequired[
        "capo_acm.types.extended_key_usage_list.ExtendedKeyUsageList"
    ]
    """<p>Contains a list of Extended Key Usage X.509 v3 extension objects. Each object specifies a purpose for which the certificate public key can be used and consists of a name and an object identifier (OID). </p>"""
    certificate_authority_arn: NotRequired["capo_acm.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the private certificate authority (CA) that issued the certificate. This has the following format: </p> <p> <code>arn:aws:acm-pca:region:account:certificate-authority/12345678-1234-1234-1234-123456789012</code> </p>"""
    renewal_eligibility: NotRequired[
        "capo_acm.types.renewal_eligibility.RenewalEligibility"
    ]
    """<p>Specifies whether the certificate is eligible for renewal. At this time, only exported private certificates can be renewed with the <a>RenewCertificate</a> command.</p>"""
    options: NotRequired["capo_acm.types.certificate_options.CertificateOptions"]
    """<p>Contains the certificate options. Certificate transparency logging opt-out is no longer available. ACM records all public certificates other than Amazon N2 certificates in a certificate transparency log.</p>"""
    update_summary: NotRequired["capo_acm.types.update_summary.UpdateSummary"]
    """<p>Contains information about the most recent update to the certificate. This field exists only when the certificate type is <code>AMAZON_ISSUED</code> and a certificate update has been requested.</p>"""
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
def _deserialize_aws_json_1_1(data: dict) -> CertificateDetail:
    out: CertificateDetail = {}  # type: ignore[typeddict-item]
    if data.get("CertificateArn") is not None:
        out["certificate_arn"] = data["CertificateArn"]
    if data.get("DomainName") is not None:
        out["domain_name"] = data["DomainName"]
    if data.get("SubjectAlternativeNames") is not None:
        import capo_acm.types.domain_list

        out["subject_alternative_names"] = (
            capo_acm.types.domain_list._deserialize_aws_json_1_1(
                data["SubjectAlternativeNames"]
            )
        )
    if data.get("ManagedBy") is not None:
        import capo_acm.types.certificate_managed_by

        out["managed_by"] = (
            capo_acm.types.certificate_managed_by._deserialize_aws_json_1_1(
                data["ManagedBy"]
            )
        )
    if data.get("DomainValidationOptions") is not None:
        import capo_acm.types.domain_validation_list

        out["domain_validation_options"] = (
            capo_acm.types.domain_validation_list._deserialize_aws_json_1_1(
                data["DomainValidationOptions"]
            )
        )
    if data.get("Serial") is not None:
        out["serial"] = data["Serial"]
    if data.get("Subject") is not None:
        out["subject"] = data["Subject"]
    if data.get("Issuer") is not None:
        out["issuer"] = data["Issuer"]
    if data.get("CreatedAt") is not None:
        import capo_acm.types.t_stamp

        out["created_at"] = capo_acm.types.t_stamp._deserialize_aws_json_1_1(
            data["CreatedAt"]
        )
    if data.get("IssuedAt") is not None:
        import capo_acm.types.t_stamp

        out["issued_at"] = capo_acm.types.t_stamp._deserialize_aws_json_1_1(
            data["IssuedAt"]
        )
    if data.get("ImportedAt") is not None:
        import capo_acm.types.t_stamp

        out["imported_at"] = capo_acm.types.t_stamp._deserialize_aws_json_1_1(
            data["ImportedAt"]
        )
    if data.get("Status") is not None:
        import capo_acm.types.certificate_status

        out["status"] = capo_acm.types.certificate_status._deserialize_aws_json_1_1(
            data["Status"]
        )
    if data.get("RevokedAt") is not None:
        import capo_acm.types.t_stamp

        out["revoked_at"] = capo_acm.types.t_stamp._deserialize_aws_json_1_1(
            data["RevokedAt"]
        )
    if data.get("RevocationReason") is not None:
        import capo_acm.types.revocation_reason

        out["revocation_reason"] = (
            capo_acm.types.revocation_reason._deserialize_aws_json_1_1(
                data["RevocationReason"]
            )
        )
    if data.get("NotBefore") is not None:
        import capo_acm.types.t_stamp

        out["not_before"] = capo_acm.types.t_stamp._deserialize_aws_json_1_1(
            data["NotBefore"]
        )
    if data.get("NotAfter") is not None:
        import capo_acm.types.t_stamp

        out["not_after"] = capo_acm.types.t_stamp._deserialize_aws_json_1_1(
            data["NotAfter"]
        )
    if data.get("KeyAlgorithm") is not None:
        import capo_acm.types.key_algorithm

        out["key_algorithm"] = capo_acm.types.key_algorithm._deserialize_aws_json_1_1(
            data["KeyAlgorithm"]
        )
    if data.get("SignatureAlgorithm") is not None:
        out["signature_algorithm"] = data["SignatureAlgorithm"]
    if data.get("InUseBy") is not None:
        import capo_acm.types.in_use_list

        out["in_use_by"] = capo_acm.types.in_use_list._deserialize_aws_json_1_1(
            data["InUseBy"]
        )
    if data.get("FailureReason") is not None:
        import capo_acm.types.failure_reason

        out["failure_reason"] = capo_acm.types.failure_reason._deserialize_aws_json_1_1(
            data["FailureReason"]
        )
    if data.get("Type") is not None:
        import capo_acm.types.certificate_type

        out["type"] = capo_acm.types.certificate_type._deserialize_aws_json_1_1(
            data["Type"]
        )
    if data.get("RenewalSummary") is not None:
        import capo_acm.types.renewal_summary

        out["renewal_summary"] = (
            capo_acm.types.renewal_summary._deserialize_aws_json_1_1(
                data["RenewalSummary"]
            )
        )
    if data.get("KeyUsages") is not None:
        import capo_acm.types.key_usage_list

        out["key_usages"] = capo_acm.types.key_usage_list._deserialize_aws_json_1_1(
            data["KeyUsages"]
        )
    if data.get("ExtendedKeyUsages") is not None:
        import capo_acm.types.extended_key_usage_list

        out["extended_key_usages"] = (
            capo_acm.types.extended_key_usage_list._deserialize_aws_json_1_1(
                data["ExtendedKeyUsages"]
            )
        )
    if data.get("CertificateAuthorityArn") is not None:
        out["certificate_authority_arn"] = data["CertificateAuthorityArn"]
    if data.get("RenewalEligibility") is not None:
        import capo_acm.types.renewal_eligibility

        out["renewal_eligibility"] = (
            capo_acm.types.renewal_eligibility._deserialize_aws_json_1_1(
                data["RenewalEligibility"]
            )
        )
    if data.get("Options") is not None:
        import capo_acm.types.certificate_options

        out["options"] = capo_acm.types.certificate_options._deserialize_aws_json_1_1(
            data["Options"]
        )
    if data.get("UpdateSummary") is not None:
        import capo_acm.types.update_summary

        out["update_summary"] = capo_acm.types.update_summary._deserialize_aws_json_1_1(
            data["UpdateSummary"]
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
