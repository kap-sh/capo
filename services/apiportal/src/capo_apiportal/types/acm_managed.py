"""Generated from Smithy shape ``com.amazonaws.apiportal#ACMManaged``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_apiportal.types.certificate_arn
    import capo_apiportal.types.portal_domain_name


class ACMManaged(TypedDict, closed=True):
    domain_name: "capo_apiportal.types.portal_domain_name.PortalDomainName"
    """The custom domain name for the portal."""
    certificate_arn: "capo_apiportal.types.certificate_arn.CertificateArn"
    """The ARN of the ACM certificate for the domain. The certificate must be in us-east-1, issued, not private, and must cover the domain name."""


# --- restJson1 ser/de ---
def serialize_json(value: ACMManaged) -> dict:
    out: dict = {}
    out["domainName"] = value["domain_name"]
    out["certificateArn"] = value["certificate_arn"]
    return out


def deserialize_json(data: dict) -> ACMManaged:
    out: ACMManaged = {}  # type: ignore[typeddict-item]
    if data.get("domainName") is not None:
        out["domain_name"] = data["domainName"]
    else:
        out["domain_name"] = ""
    if data.get("certificateArn") is not None:
        out["certificate_arn"] = data["certificateArn"]
    else:
        out["certificate_arn"] = ""
    return out
