"""Generated from Smithy shape ``com.amazonaws.lightsail#DomainValidationRecord``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.certificate_domain_validation_status
    import capo_lightsail.types.dns_record_creation_state
    import capo_lightsail.types.domain_name
    import capo_lightsail.types.resource_record


class DomainValidationRecord(TypedDict, closed=True):
    domain_name: NotRequired["capo_lightsail.types.domain_name.DomainName"]
    """<p>The domain name of the certificate validation record. For example, <code>example.com</code> or <code>www.example.com</code>.</p>"""
    resource_record: NotRequired["capo_lightsail.types.resource_record.ResourceRecord"]
    """<p>An object that describes the DNS records to add to your domain's DNS to validate it for the certificate.</p>"""
    dns_record_creation_state: NotRequired[
        "capo_lightsail.types.dns_record_creation_state.DnsRecordCreationState"
    ]
    """<p>An object that describes the state of the canonical name (CNAME) records that are automatically added by Lightsail to the DNS of the domain to validate domain ownership.</p>"""
    validation_status: NotRequired[
        "capo_lightsail.types.certificate_domain_validation_status.CertificateDomainValidationStatus"
    ]
    """<p>The validation status of the record.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DomainValidationRecord:
    out: DomainValidationRecord = {}  # type: ignore[typeddict-item]
    if data.get("domainName") is not None:
        out["domain_name"] = data["domainName"]
    if data.get("resourceRecord") is not None:
        import capo_lightsail.types.resource_record

        out["resource_record"] = (
            capo_lightsail.types.resource_record._deserialize_aws_json_1_1(
                data["resourceRecord"]
            )
        )
    if data.get("dnsRecordCreationState") is not None:
        import capo_lightsail.types.dns_record_creation_state

        out["dns_record_creation_state"] = (
            capo_lightsail.types.dns_record_creation_state._deserialize_aws_json_1_1(
                data["dnsRecordCreationState"]
            )
        )
    if data.get("validationStatus") is not None:
        import capo_lightsail.types.certificate_domain_validation_status

        out["validation_status"] = (
            capo_lightsail.types.certificate_domain_validation_status._deserialize_aws_json_1_1(
                data["validationStatus"]
            )
        )
    return out
