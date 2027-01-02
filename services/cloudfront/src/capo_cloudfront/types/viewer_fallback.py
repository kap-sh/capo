"""Generated from Smithy shape ``com.amazonaws.cloudfront#ViewerFallback``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.string


class ViewerFallback(TypedDict, closed=True):
    distribution_id: NotRequired["capo_cloudfront.types.string.string"]
    """<p>The ID of the distribution whose certificate CloudFront uses to establish TLS connections for viewer requests that don't include SNI.</p>"""


# --- restXml ser/de ---
def _serialize_xml(value: ViewerFallback, parent: Element, tag: str) -> None:
    el = SubElement(parent, tag)
    if "distribution_id" in value:
        SubElement(el, "DistributionId").text = str(value["distribution_id"])


def _deserialize_xml(el: Element) -> ViewerFallback:
    out: ViewerFallback = {}  # type: ignore[typeddict-item]
    child_distribution_id = el.find("DistributionId")
    if child_distribution_id is not None:
        out["distribution_id"] = str(child_distribution_id.text or "")
    return out
