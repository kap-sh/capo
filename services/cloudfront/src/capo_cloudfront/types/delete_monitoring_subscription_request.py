"""Generated from Smithy shape ``com.amazonaws.cloudfront#DeleteMonitoringSubscriptionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_cloudfront._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_cloudfront.types.string


class DeleteMonitoringSubscriptionRequest(TypedDict, closed=True):
    distribution_id: "capo_cloudfront.types.string.string"
    """<p>The ID of the distribution that you are disabling metrics for.</p>"""


# --- restXml ser/de ---
def _serialize_xml(
    value: DeleteMonitoringSubscriptionRequest, parent: Element, tag: str
) -> None:
    SubElement(parent, tag)
