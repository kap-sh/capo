"""Generated from Smithy shape ``com.amazonaws.appsync#DomainNameConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appsync.types.certificate_arn
    import capo_appsync.types.description
    import capo_appsync.types.domain_name
    import capo_appsync.types.string
    import capo_appsync.types.tag_map


class DomainNameConfig(TypedDict, closed=True):
    domain_name: NotRequired["capo_appsync.types.domain_name.DomainName"]
    """<p>The domain name.</p>"""
    description: NotRequired["capo_appsync.types.description.Description"]
    """<p>A description of the <code>DomainName</code> configuration.</p>"""
    certificate_arn: NotRequired["capo_appsync.types.certificate_arn.CertificateArn"]
    """<p>The Amazon Resource Name (ARN) of the certificate. This can be an Certificate Manager (ACM) certificate or an Identity and Access Management (IAM) server certificate.</p>"""
    appsync_domain_name: NotRequired["capo_appsync.types.string.String"]
    """<p>The domain name that AppSync provides.</p>"""
    hosted_zone_id: NotRequired["capo_appsync.types.string.String"]
    """<p>The ID of your Amazon Route 53 hosted zone.</p>"""
    tags: NotRequired["capo_appsync.types.tag_map.TagMap"]
    domain_name_arn: NotRequired["capo_appsync.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the domain name.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DomainNameConfig:
    out: DomainNameConfig = {}  # type: ignore[typeddict-item]
    if data.get("domainName") is not None:
        out["domain_name"] = data["domainName"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("certificateArn") is not None:
        out["certificate_arn"] = data["certificateArn"]
    if data.get("appsyncDomainName") is not None:
        out["appsync_domain_name"] = data["appsyncDomainName"]
    if data.get("hostedZoneId") is not None:
        out["hosted_zone_id"] = data["hostedZoneId"]
    if data.get("tags") is not None:
        import capo_appsync.types.tag_map

        out["tags"] = capo_appsync.types.tag_map._deserialize_json(data["tags"])
    if data.get("domainNameArn") is not None:
        out["domain_name_arn"] = data["domainNameArn"]
    return out
