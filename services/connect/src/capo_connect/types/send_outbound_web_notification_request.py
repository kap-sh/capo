"""Generated from Smithy shape ``com.amazonaws.connect#SendOutboundWebNotificationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.client_token
    import capo_connect.types.instance_id
    import capo_connect.types.timestamp
    import capo_connect.types.web_browser_id
    import capo_connect.types.web_notification_content
    import capo_connect.types.web_notification_source
    import capo_connect.types.web_session_id
    import capo_connect.types.widget_destination


class SendOutboundWebNotificationRequest(TypedDict, closed=True):
    instance_id: "capo_connect.types.instance_id.InstanceId"
    """<p>The identifier of the Connect Customer instance. You can <a href="https://docs.aws.amazon.com/connect/latest/adminguide/find-instance-arn.html">find the instance ID</a> in the Amazon Resource Name (ARN) of the instance.</p>"""
    client_token: NotRequired["capo_connect.types.client_token.ClientToken"]
    """<p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If not provided, the Amazon Web Services SDK populates this field. For more information about idempotency, see <a href="https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/">Making retries safe with idempotent APIs</a>.</p>"""
    browser_id: "capo_connect.types.web_browser_id.WebBrowserId"
    """<p>A unique identifier for the customer's web browser instance to which the notification is being sent.</p>"""
    session_id: "capo_connect.types.web_session_id.WebSessionId"
    """<p>A unique identifier for the customer's web session to which the notification is being sent.</p>"""
    expires_at: "capo_connect.types.timestamp.Timestamp"
    """<p>The timestamp, in Unix epoch time format, at which the web notification expires. After this time, the notification is no longer delivered to the customer's browser.</p>"""
    source: "capo_connect.types.web_notification_source.WebNotificationSource"
    """<p>The source of the web notification. A <code>SourceCampaign</code> object identifies the campaign and outbound request that triggered this notification.</p>"""
    destination: "capo_connect.types.widget_destination.WidgetDestination"
    """<p>The destination for the web notification, specifying the communication widget that delivers the notification and the customer profile of the recipient.</p>"""
    content: "capo_connect.types.web_notification_content.WebNotificationContent"
    """<p>The content of the web notification, including the notification type, the view to render, and any optional attributes used to populate it.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SendOutboundWebNotificationRequest) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    out["BrowserId"] = value["browser_id"]
    out["SessionId"] = value["session_id"]
    import capo_connect.types.timestamp

    out["ExpiresAt"] = capo_connect.types.timestamp._serialize_json(value["expires_at"])
    import capo_connect.types.web_notification_source

    out["Source"] = capo_connect.types.web_notification_source._serialize_json(
        value["source"]
    )
    import capo_connect.types.widget_destination

    out["Destination"] = capo_connect.types.widget_destination._serialize_json(
        value["destination"]
    )
    import capo_connect.types.web_notification_content

    out["Content"] = capo_connect.types.web_notification_content._serialize_json(
        value["content"]
    )
    return out
