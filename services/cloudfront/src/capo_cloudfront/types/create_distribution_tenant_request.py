"""Generated from Smithy shape ``com.amazonaws.cloudfront#CreateDistributionTenantRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.boolean
    import capo_cloudfront.types.customizations
    import capo_cloudfront.types.domain_list
    import capo_cloudfront.types.managed_certificate_request
    import capo_cloudfront.types.on_domain_takeover
    import capo_cloudfront.types.parameters
    import capo_cloudfront.types.string
    import capo_cloudfront.types.tags


class CreateDistributionTenantRequest(TypedDict, closed=True):
    distribution_id: "capo_cloudfront.types.string.string"
    """<p>The ID of the multi-tenant distribution to use for creating the distribution tenant.</p>"""
    name: "capo_cloudfront.types.string.string"
    """<p>The name of the distribution tenant. Enter a friendly identifier that is unique within your Amazon Web Services account. This name can't be updated after you create the distribution tenant.</p>"""
    domains: "capo_cloudfront.types.domain_list.DomainList"
    """<p>The domains associated with the distribution tenant. You must specify at least one domain in the request.</p>"""
    tags: NotRequired["capo_cloudfront.types.tags.Tags"]
    customizations: NotRequired["capo_cloudfront.types.customizations.Customizations"]
    """<p>Customizations for the distribution tenant. For each distribution tenant, you can specify the geographic restrictions, and the Amazon Resource Names (ARNs) for the ACM certificate and WAF web ACL. These are specific values that you can override or disable from the multi-tenant distribution that was used to create the distribution tenant.</p>"""
    parameters: NotRequired["capo_cloudfront.types.parameters.Parameters"]
    """<p>A list of parameter values to add to the resource. A parameter is specified as a key-value pair. A valid parameter value must exist for any parameter that is marked as required in the multi-tenant distribution.</p>"""
    connection_group_id: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The ID of the connection group to associate with the distribution tenant.</p>"""
    managed_certificate_request: NotRequired[
        "capo_cloudfront.types.managed_certificate_request.ManagedCertificateRequest"
    ]
    """<p>The configuration for the CloudFront managed ACM certificate request.</p>"""
    enabled: NotRequired["capo_cloudfront.types.boolean.boolean"]
    """<p>Indicates whether the distribution tenant should be enabled when created. If the distribution tenant is disabled, the distribution tenant won't serve traffic.</p>"""
    on_domain_takeover: NotRequired[
        "capo_cloudfront.types.on_domain_takeover.OnDomainTakeover"
    ]
    """<p>Specifies whether CloudFront moves a domain in this request to this distribution tenant when the domain is already associated with another standard distribution or distribution tenant. Valid values are:</p> <ul> <li> <p> <code>allow</code> – CloudFront moves the domain to this distribution tenant when the domain's DNS points to this distribution tenant.</p> </li> <li> <p> <code>reject</code> – CloudFront doesn't move the domain, and the request fails if the domain is associated with another resource. This is the default if you don't specify a value.</p> </li> </ul>"""


# --- restXml ser/de ---
def _serialize_xml(
    value: CreateDistributionTenantRequest, parent: Element, tag: str
) -> None:
    el = SubElement(parent, tag)
    SubElement(el, "DistributionId").text = str(value["distribution_id"])
    SubElement(el, "Name").text = str(value["name"])
    import capo_cloudfront.types.domain_list

    capo_cloudfront.types.domain_list._serialize_xml(value["domains"], el, "Domains")
    if "tags" in value:
        import capo_cloudfront.types.tags

        capo_cloudfront.types.tags._serialize_xml(value["tags"], el, "Tags")
    if "customizations" in value:
        import capo_cloudfront.types.customizations

        capo_cloudfront.types.customizations._serialize_xml(
            value["customizations"], el, "Customizations"
        )
    if "parameters" in value:
        import capo_cloudfront.types.parameters

        capo_cloudfront.types.parameters._serialize_xml(
            value["parameters"], el, "Parameters"
        )
    if "connection_group_id" in value:
        SubElement(el, "ConnectionGroupId").text = str(value["connection_group_id"])
    if "managed_certificate_request" in value:
        import capo_cloudfront.types.managed_certificate_request

        capo_cloudfront.types.managed_certificate_request._serialize_xml(
            value["managed_certificate_request"], el, "ManagedCertificateRequest"
        )
    if "enabled" in value:
        SubElement(el, "Enabled").text = "true" if value["enabled"] else "false"
    if "on_domain_takeover" in value:
        import capo_cloudfront.types.on_domain_takeover

        capo_cloudfront.types.on_domain_takeover._serialize_xml(
            value["on_domain_takeover"], el, "OnDomainTakeover"
        )
