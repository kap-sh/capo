"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsCertificateManagerCertificateDomainValidationOption``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.aws_certificate_manager_certificate_resource_record
    import capo_securityhub.types.non_empty_string
    import capo_securityhub.types.string_list


class AwsCertificateManagerCertificateDomainValidationOption(TypedDict, closed=True):
    domain_name: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>A fully qualified domain name (FQDN) in the certificate.</p>"""
    resource_record: NotRequired[
        "capo_securityhub.types.aws_certificate_manager_certificate_resource_record.AwsCertificateManagerCertificateResourceRecord"
    ]
    """<p>The CNAME record that is added to the DNS database for domain validation.</p>"""
    validation_domain: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The domain name that Certificate Manager uses to send domain validation emails.</p>"""
    validation_emails: NotRequired["capo_securityhub.types.string_list.StringList"]
    """<p>A list of email addresses that Certificate Manager uses to send domain validation emails.</p>"""
    validation_method: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The method used to validate the domain name.</p>"""
    validation_status: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The validation status of the domain name.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(
    value: AwsCertificateManagerCertificateDomainValidationOption,
) -> dict:
    out: dict = {}
    if "domain_name" in value:
        out["DomainName"] = value["domain_name"]
    if "resource_record" in value:
        import capo_securityhub.types.aws_certificate_manager_certificate_resource_record

        out["ResourceRecord"] = (
            capo_securityhub.types.aws_certificate_manager_certificate_resource_record._serialize_json(
                value["resource_record"]
            )
        )
    if "validation_domain" in value:
        out["ValidationDomain"] = value["validation_domain"]
    if "validation_emails" in value:
        import capo_securityhub.types.string_list

        out["ValidationEmails"] = capo_securityhub.types.string_list._serialize_json(
            value["validation_emails"]
        )
    if "validation_method" in value:
        out["ValidationMethod"] = value["validation_method"]
    if "validation_status" in value:
        out["ValidationStatus"] = value["validation_status"]
    return out


def _deserialize_json(
    data: dict,
) -> AwsCertificateManagerCertificateDomainValidationOption:
    out: AwsCertificateManagerCertificateDomainValidationOption = {}  # type: ignore[typeddict-item]
    if data.get("DomainName") is not None:
        out["domain_name"] = data["DomainName"]
    if data.get("ResourceRecord") is not None:
        import capo_securityhub.types.aws_certificate_manager_certificate_resource_record

        out["resource_record"] = (
            capo_securityhub.types.aws_certificate_manager_certificate_resource_record._deserialize_json(
                data["ResourceRecord"]
            )
        )
    if data.get("ValidationDomain") is not None:
        out["validation_domain"] = data["ValidationDomain"]
    if data.get("ValidationEmails") is not None:
        import capo_securityhub.types.string_list

        out["validation_emails"] = capo_securityhub.types.string_list._deserialize_json(
            data["ValidationEmails"]
        )
    if data.get("ValidationMethod") is not None:
        out["validation_method"] = data["ValidationMethod"]
    if data.get("ValidationStatus") is not None:
        out["validation_status"] = data["ValidationStatus"]
    return out
