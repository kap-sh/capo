"""Generated from Smithy shape ``com.amazonaws.lightsail#SetupInstanceHttpsRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.certificate_provider
    import capo_lightsail.types.email_address
    import capo_lightsail.types.resource_name
    import capo_lightsail.types.setup_domain_name_list


class SetupInstanceHttpsRequest(TypedDict, closed=True):
    instance_name: "capo_lightsail.types.resource_name.ResourceName"
    """<p>The name of the Lightsail instance.</p>"""
    email_address: "capo_lightsail.types.email_address.EmailAddress"
    """<p>The contact method for SSL/TLS certificate renewal alerts. You can enter one email address. </p>"""
    domain_names: "capo_lightsail.types.setup_domain_name_list.SetupDomainNameList"
    """<p>The name of the domain and subdomains that were specified for the SSL/TLS certificate.</p>"""
    certificate_provider: (
        "capo_lightsail.types.certificate_provider.CertificateProvider"
    )
    """<p>The certificate authority that issues the SSL/TLS certificate.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SetupInstanceHttpsRequest) -> dict:
    out: dict = {}
    out["instanceName"] = value["instance_name"]
    out["emailAddress"] = value["email_address"]
    import capo_lightsail.types.setup_domain_name_list

    out["domainNames"] = (
        capo_lightsail.types.setup_domain_name_list._serialize_aws_json_1_1(
            value["domain_names"]
        )
    )
    import capo_lightsail.types.certificate_provider

    out["certificateProvider"] = (
        capo_lightsail.types.certificate_provider._serialize_aws_json_1_1(
            value["certificate_provider"]
        )
    )
    return out


def _redact_sensitive(value: SetupInstanceHttpsRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "email_address" in value:
        out["email_address"] = "*** Sensitive Data Redacted ***"
    return out
