"""Generated from Smithy shape ``com.amazonaws.cloudfront#CreateMonitoringSubscriptionResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudfront._protocol.xml import Element

if TYPE_CHECKING:
    import capo_cloudfront.types.monitoring_subscription


class CreateMonitoringSubscriptionResult(TypedDict, closed=True):
    monitoring_subscription: NotRequired[
        "capo_cloudfront.types.monitoring_subscription.MonitoringSubscription"
    ]
    """<p>A monitoring subscription. This structure contains information about whether additional CloudWatch metrics are enabled for a given CloudFront distribution.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> CreateMonitoringSubscriptionResult:
    out: CreateMonitoringSubscriptionResult = {}  # type: ignore[typeddict-item]
    child_monitoring_subscription = el.find("MonitoringSubscription")
    if child_monitoring_subscription is not None:
        import capo_cloudfront.types.monitoring_subscription

        out["monitoring_subscription"] = (
            capo_cloudfront.types.monitoring_subscription._deserialize_xml(
                child_monitoring_subscription
            )
        )
    return out
