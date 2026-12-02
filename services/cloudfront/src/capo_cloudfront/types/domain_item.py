"""Generated from Smithy shape ``com.amazonaws.cloudfront#DomainItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.serve_on
    import capo_cloudfront.types.string


class DomainItem(TypedDict, closed=True):
    domain: "capo_cloudfront.types.string.string"
    """<p>The domain name.</p>"""
    serve_on: NotRequired["capo_cloudfront.types.serve_on.ServeOn"]
    """<p>Specifies which requests for this domain CloudFront routes to the distribution tenant. Valid values are:</p> <ul> <li> <p> <code>any</code> – CloudFront routes requests for this domain to the distribution tenant regardless of the IP address that they arrive on. This is the default if you don't specify a value.</p> </li> <li> <p> <code>anycast-ip-list-only</code> – CloudFront routes requests for this domain to the distribution tenant only when they arrive on the Anycast static IPs of the distribution tenant's connection group. CloudFront treats requests that arrive on other IP addresses as requests for an unknown domain.</p> </li> </ul>"""


# --- restXml ser/de ---
def serialize_xml(value: DomainItem, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    SubElement(el, "Domain").text = str(value["domain"])
    if "serve_on" in value:
        import capo_cloudfront.types.serve_on

        capo_cloudfront.types.serve_on.serialize_xml(value["serve_on"], el, "ServeOn")


def deserialize_xml(el: Element) -> DomainItem:
    out: DomainItem = {}  # type: ignore[typeddict-item]
    child_domain = el.find("Domain")
    if child_domain is not None:
        out["domain"] = str(child_domain.text or "")
    else:
        out["domain"] = ""
    child_serve_on = el.find("ServeOn")
    if child_serve_on is not None:
        import capo_cloudfront.types.serve_on

        out["serve_on"] = capo_cloudfront.types.serve_on.deserialize_xml(child_serve_on)
    return out
