"""Generated from Smithy shape ``com.amazonaws.pinpointemail#GetDeliverabilityDashboardOptionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint_email.types.deliverability_dashboard_account_status
    import capo_pinpoint_email.types.domain_deliverability_tracking_options
    import capo_pinpoint_email.types.enabled
    import capo_pinpoint_email.types.timestamp


class GetDeliverabilityDashboardOptionsResponse(TypedDict, closed=True):
    dashboard_enabled: "capo_pinpoint_email.types.enabled.Enabled"
    """<p>Specifies whether the Deliverability dashboard is enabled for your Amazon Pinpoint account. If this value is <code>true</code>, the dashboard is enabled.</p>"""
    subscription_expiry_date: NotRequired[
        "capo_pinpoint_email.types.timestamp.Timestamp"
    ]
    """<p>The date, in Unix time format, when your current subscription to the Deliverability dashboard is scheduled to expire, if your subscription is scheduled to expire at the end of the current calendar month. This value is null if you have an active subscription that isn’t due to expire at the end of the month.</p>"""
    account_status: NotRequired[
        "capo_pinpoint_email.types.deliverability_dashboard_account_status.DeliverabilityDashboardAccountStatus"
    ]
    """<p>The current status of your Deliverability dashboard subscription. If this value is <code>PENDING_EXPIRATION</code>, your subscription is scheduled to expire at the end of the current calendar month.</p>"""
    active_subscribed_domains: NotRequired[
        "capo_pinpoint_email.types.domain_deliverability_tracking_options.DomainDeliverabilityTrackingOptions"
    ]
    """<p>An array of objects, one for each verified domain that you use to send email and currently has an active Deliverability dashboard subscription that isn’t scheduled to expire at the end of the current calendar month.</p>"""
    pending_expiration_subscribed_domains: NotRequired[
        "capo_pinpoint_email.types.domain_deliverability_tracking_options.DomainDeliverabilityTrackingOptions"
    ]
    """<p>An array of objects, one for each verified domain that you use to send email and currently has an active Deliverability dashboard subscription that's scheduled to expire at the end of the current calendar month.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetDeliverabilityDashboardOptionsResponse:
    out: GetDeliverabilityDashboardOptionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("DashboardEnabled") is not None:
        out["dashboard_enabled"] = data["DashboardEnabled"]
    else:
        out["dashboard_enabled"] = False
    if data.get("SubscriptionExpiryDate") is not None:
        import capo_pinpoint_email.types.timestamp

        out["subscription_expiry_date"] = (
            capo_pinpoint_email.types.timestamp._deserialize_json(
                data["SubscriptionExpiryDate"]
            )
        )
    if data.get("AccountStatus") is not None:
        import capo_pinpoint_email.types.deliverability_dashboard_account_status

        out["account_status"] = (
            capo_pinpoint_email.types.deliverability_dashboard_account_status._deserialize_json(
                data["AccountStatus"]
            )
        )
    if data.get("ActiveSubscribedDomains") is not None:
        import capo_pinpoint_email.types.domain_deliverability_tracking_options

        out["active_subscribed_domains"] = (
            capo_pinpoint_email.types.domain_deliverability_tracking_options._deserialize_json(
                data["ActiveSubscribedDomains"]
            )
        )
    if data.get("PendingExpirationSubscribedDomains") is not None:
        import capo_pinpoint_email.types.domain_deliverability_tracking_options

        out["pending_expiration_subscribed_domains"] = (
            capo_pinpoint_email.types.domain_deliverability_tracking_options._deserialize_json(
                data["PendingExpirationSubscribedDomains"]
            )
        )
    return out
