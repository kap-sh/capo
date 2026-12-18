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
def serialize_xml(
    value: DeleteMonitoringSubscriptionRequest, parent: Element, tag: str
) -> None:
    SubElement(parent, tag)


def deserialize_xml(el: Element) -> DeleteMonitoringSubscriptionRequest:
    out: DeleteMonitoringSubscriptionRequest = {}  # type: ignore[typeddict-item]
    child_distribution_id = el.find("DistributionId")
    if child_distribution_id is not None:
        out["distribution_id"] = str(child_distribution_id.text or "")
    else:
        out["distribution_id"] = ""
    return out
