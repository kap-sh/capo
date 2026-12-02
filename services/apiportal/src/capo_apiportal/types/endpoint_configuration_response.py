"""Generated from Smithy shape ``com.amazonaws.apiportal#EndpointConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apiportal.types.certificate_arn
    import capo_apiportal.types.hosted_zone_id
    import capo_apiportal.types.portal_domain_name


class EndpointConfigurationResponse(TypedDict, closed=True):
    domain_name: NotRequired["capo_apiportal.types.portal_domain_name.PortalDomainName"]
    """The custom domain name of the portal. Absent if the portal has no custom domain."""
    certificate_arn: NotRequired["capo_apiportal.types.certificate_arn.CertificateArn"]
    """The ARN of the ACM certificate for the custom domain. Absent if the portal has no custom domain."""
    portal_domain_hosted_zone_id: "capo_apiportal.types.hosted_zone_id.HostedZoneId"
    """The ID of the hosted zone for the portal's distribution. Use it to create an alias record for a custom domain."""
    portal_default_domain_name: (
        "capo_apiportal.types.portal_domain_name.PortalDomainName"
    )
    """The default domain name assigned to the portal."""


# --- restJson1 ser/de ---
def serialize_json(value: EndpointConfigurationResponse) -> dict:
    out: dict = {}
    if "domain_name" in value:
        out["domainName"] = value["domain_name"]
    if "certificate_arn" in value:
        out["certificateArn"] = value["certificate_arn"]
    out["portalDomainHostedZoneId"] = value["portal_domain_hosted_zone_id"]
    out["portalDefaultDomainName"] = value["portal_default_domain_name"]
    return out


def deserialize_json(data: dict) -> EndpointConfigurationResponse:
    out: EndpointConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("domainName") is not None:
        out["domain_name"] = data["domainName"]
    if data.get("certificateArn") is not None:
        out["certificate_arn"] = data["certificateArn"]
    if data.get("portalDomainHostedZoneId") is not None:
        out["portal_domain_hosted_zone_id"] = data["portalDomainHostedZoneId"]
    else:
        out["portal_domain_hosted_zone_id"] = ""
    if data.get("portalDefaultDomainName") is not None:
        out["portal_default_domain_name"] = data["portalDefaultDomainName"]
    else:
        out["portal_default_domain_name"] = ""
    return out
