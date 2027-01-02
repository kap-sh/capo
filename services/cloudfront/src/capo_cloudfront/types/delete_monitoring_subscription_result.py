"""Generated from Smithy shape ``com.amazonaws.cloudfront#DeleteMonitoringSubscriptionResult``."""

from typing_extensions import TypedDict

from capo_cloudfront._protocol.xml import Element


class DeleteMonitoringSubscriptionResult(TypedDict, closed=True):
    pass


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> DeleteMonitoringSubscriptionResult:
    out: DeleteMonitoringSubscriptionResult = {}  # type: ignore[typeddict-item]
    return out
