"""Generated from Smithy shape ``com.amazonaws.cloudfront#ListDomainConflictsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.distribution_resource_id
    import capo_cloudfront.types.integer
    import capo_cloudfront.types.string


class ListDomainConflictsRequest(TypedDict, closed=True):
    domain: "capo_cloudfront.types.string.string"
    """<p>The domain to check for conflicts.</p>"""
    domain_control_validation_resource: (
        "capo_cloudfront.types.distribution_resource_id.DistributionResourceId"
    )
    """<p>The distribution resource identifier. This can be the standard distribution or distribution tenant that has a valid certificate, which covers the domain that you specify.</p>"""
    max_items: NotRequired["capo_cloudfront.types.integer.integer"]
    """<p>The maximum number of domain conflicts to return.</p>"""
    marker: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The marker for the next set of domain conflicts.</p>"""


# --- restXml ser/de ---
def _serialize_xml(
    value: ListDomainConflictsRequest, parent: Element, tag: str
) -> None:
    el = SubElement(parent, tag)
    SubElement(el, "Domain").text = str(value["domain"])
    import capo_cloudfront.types.distribution_resource_id

    capo_cloudfront.types.distribution_resource_id._serialize_xml(
        value["domain_control_validation_resource"],
        el,
        "DomainControlValidationResource",
    )
    if "max_items" in value:
        SubElement(el, "MaxItems").text = str(value["max_items"])
    if "marker" in value:
        SubElement(el, "Marker").text = str(value["marker"])
