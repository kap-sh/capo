"""Generated from Smithy shape ``com.amazonaws.cloudfront#DomainResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.domain_status
    import capo_cloudfront.types.serve_on
    import capo_cloudfront.types.status_reason_code
    import capo_cloudfront.types.string


class DomainResult(TypedDict, closed=True):
    domain: "capo_cloudfront.types.string.string"
    """<p>The specified domain.</p>"""
    status: NotRequired["capo_cloudfront.types.domain_status.DomainStatus"]
    """<p>Whether the domain is active or inactive.</p>"""
    status_reason_code: NotRequired[
        "capo_cloudfront.types.status_reason_code.StatusReasonCode"
    ]
    """<p>The reason for the domain's status. CloudFront evaluates the reason when the distribution tenant is created or updated. Valid values are:</p> <ul> <li> <p> <code>https-tenant-certificate</code> – The domain is active, and a valid certificate on the distribution tenant covers it. CloudFront uses that certificate for HTTPS requests for the domain.</p> </li> <li> <p> <code>https-distribution-certificate</code> – The domain is active, and a valid certificate on the multi-tenant distribution covers it. The distribution tenant doesn't have a valid certificate that covers the domain. CloudFront uses the multi-tenant distribution's certificate for HTTPS requests for the domain.</p> </li> <li> <p> <code>http-only-expired-tenant-certificate</code> – The domain is active, but the certificate on the distribution tenant that covers it has expired, and no valid certificate on the multi-tenant distribution covers it. CloudFront serves the domain only over HTTP, and only if the cache behaviors of the multi-tenant distribution allow HTTP.</p> </li> <li> <p> <code>http-only-expired-distribution-certificate</code> – The domain is active, but the certificate on the multi-tenant distribution that covers it has expired, and no certificate on the distribution tenant covers it. CloudFront serves the domain only over HTTP, and only if the cache behaviors of the multi-tenant distribution allow HTTP.</p> </li> <li> <p> <code>http-only-no-covering-certificate</code> – The domain is active, but no certificate on the distribution tenant or the multi-tenant distribution covers it. CloudFront serves the domain only over HTTP, and only if the cache behaviors of the multi-tenant distribution allow HTTP.</p> </li> <li> <p> <code>domain-control-not-established</code> – The domain is inactive because CloudFront couldn't validate that you control it. CloudFront doesn't respond to viewer requests for the domain.</p> </li> <li> <p> <code>not-evaluated</code> – CloudFront hasn't evaluated a reason for the domain's status. For example, the distribution tenant hasn't been updated since CloudFront started to report status reasons.</p> </li> </ul>"""
    status_reason: NotRequired["capo_cloudfront.types.string.string"]
    """<p>Explains the reason for the domain's status.</p>"""
    serve_on: NotRequired["capo_cloudfront.types.serve_on.ServeOn"]
    """<p>Specifies which requests for this domain CloudFront routes to the distribution tenant. Valid values are:</p> <ul> <li> <p> <code>any</code> – CloudFront routes requests for this domain to the distribution tenant regardless of the IP address that they arrive on. This is the default if you don't specify a value.</p> </li> <li> <p> <code>anycast-ip-list-only</code> – CloudFront routes requests for this domain to the distribution tenant only when they arrive on the Anycast static IPs of the distribution tenant's connection group. CloudFront treats requests that arrive on other IP addresses as requests for an unknown domain.</p> </li> </ul>"""


# --- restXml ser/de ---
def serialize_xml(value: DomainResult, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    SubElement(el, "Domain").text = str(value["domain"])
    if "status" in value:
        import capo_cloudfront.types.domain_status

        capo_cloudfront.types.domain_status.serialize_xml(value["status"], el, "Status")
    if "status_reason_code" in value:
        import capo_cloudfront.types.status_reason_code

        capo_cloudfront.types.status_reason_code.serialize_xml(
            value["status_reason_code"], el, "StatusReasonCode"
        )
    if "status_reason" in value:
        SubElement(el, "StatusReason").text = str(value["status_reason"])
    if "serve_on" in value:
        import capo_cloudfront.types.serve_on

        capo_cloudfront.types.serve_on.serialize_xml(value["serve_on"], el, "ServeOn")


def deserialize_xml(el: Element) -> DomainResult:
    out: DomainResult = {}  # type: ignore[typeddict-item]
    child_domain = el.find("Domain")
    if child_domain is not None:
        out["domain"] = str(child_domain.text or "")
    else:
        out["domain"] = ""
    child_status = el.find("Status")
    if child_status is not None:
        import capo_cloudfront.types.domain_status

        out["status"] = capo_cloudfront.types.domain_status.deserialize_xml(
            child_status
        )
    child_status_reason_code = el.find("StatusReasonCode")
    if child_status_reason_code is not None:
        import capo_cloudfront.types.status_reason_code

        out["status_reason_code"] = (
            capo_cloudfront.types.status_reason_code.deserialize_xml(
                child_status_reason_code
            )
        )
    child_status_reason = el.find("StatusReason")
    if child_status_reason is not None:
        out["status_reason"] = str(child_status_reason.text or "")
    child_serve_on = el.find("ServeOn")
    if child_serve_on is not None:
        import capo_cloudfront.types.serve_on

        out["serve_on"] = capo_cloudfront.types.serve_on.deserialize_xml(child_serve_on)
    return out
