"""Generated from Smithy shape ``com.amazonaws.pinpoint#DirectMessageConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.adm_message
    import capo_pinpoint.types.apns_message
    import capo_pinpoint.types.baidu_message
    import capo_pinpoint.types.default_message
    import capo_pinpoint.types.default_push_notification_message
    import capo_pinpoint.types.email_message
    import capo_pinpoint.types.gcm_message
    import capo_pinpoint.types.sms_message
    import capo_pinpoint.types.voice_message


class DirectMessageConfiguration(TypedDict, closed=True):
    adm_message: NotRequired["capo_pinpoint.types.adm_message.ADMMessage"]
    """<p>The default push notification message for the ADM (Amazon Device Messaging) channel. This message overrides the default push notification message (DefaultPushNotificationMessage).</p>"""
    apns_message: NotRequired["capo_pinpoint.types.apns_message.APNSMessage"]
    """<p>The default push notification message for the APNs (Apple Push Notification service) channel. This message overrides the default push notification message (DefaultPushNotificationMessage).</p>"""
    baidu_message: NotRequired["capo_pinpoint.types.baidu_message.BaiduMessage"]
    """<p>The default push notification message for the Baidu (Baidu Cloud Push) channel. This message overrides the default push notification message (DefaultPushNotificationMessage).</p>"""
    default_message: NotRequired["capo_pinpoint.types.default_message.DefaultMessage"]
    """<p>The default message for all channels.</p>"""
    default_push_notification_message: NotRequired[
        "capo_pinpoint.types.default_push_notification_message.DefaultPushNotificationMessage"
    ]
    """<p>The default push notification message for all push notification channels.</p>"""
    email_message: NotRequired["capo_pinpoint.types.email_message.EmailMessage"]
    """<p>The default message for the email channel. This message overrides the default message (DefaultMessage).</p>"""
    gcm_message: NotRequired["capo_pinpoint.types.gcm_message.GCMMessage"]
    """<p>The default push notification message for the GCM channel, which is used to send notifications through the Firebase Cloud Messaging (FCM), formerly Google Cloud Messaging (GCM), service. This message overrides the default push notification message (DefaultPushNotificationMessage).</p>"""
    sms_message: NotRequired["capo_pinpoint.types.sms_message.SMSMessage"]
    """<p>The default message for the SMS channel. This message overrides the default message (DefaultMessage).</p>"""
    voice_message: NotRequired["capo_pinpoint.types.voice_message.VoiceMessage"]
    """<p>The default message for the voice channel. This message overrides the default message (DefaultMessage).</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DirectMessageConfiguration) -> dict:
    out: dict = {}
    if "adm_message" in value:
        import capo_pinpoint.types.adm_message

        out["ADMMessage"] = capo_pinpoint.types.adm_message._serialize_json(
            value["adm_message"]
        )
    if "apns_message" in value:
        import capo_pinpoint.types.apns_message

        out["APNSMessage"] = capo_pinpoint.types.apns_message._serialize_json(
            value["apns_message"]
        )
    if "baidu_message" in value:
        import capo_pinpoint.types.baidu_message

        out["BaiduMessage"] = capo_pinpoint.types.baidu_message._serialize_json(
            value["baidu_message"]
        )
    if "default_message" in value:
        import capo_pinpoint.types.default_message

        out["DefaultMessage"] = capo_pinpoint.types.default_message._serialize_json(
            value["default_message"]
        )
    if "default_push_notification_message" in value:
        import capo_pinpoint.types.default_push_notification_message

        out["DefaultPushNotificationMessage"] = (
            capo_pinpoint.types.default_push_notification_message._serialize_json(
                value["default_push_notification_message"]
            )
        )
    if "email_message" in value:
        import capo_pinpoint.types.email_message

        out["EmailMessage"] = capo_pinpoint.types.email_message._serialize_json(
            value["email_message"]
        )
    if "gcm_message" in value:
        import capo_pinpoint.types.gcm_message

        out["GCMMessage"] = capo_pinpoint.types.gcm_message._serialize_json(
            value["gcm_message"]
        )
    if "sms_message" in value:
        import capo_pinpoint.types.sms_message

        out["SMSMessage"] = capo_pinpoint.types.sms_message._serialize_json(
            value["sms_message"]
        )
    if "voice_message" in value:
        import capo_pinpoint.types.voice_message

        out["VoiceMessage"] = capo_pinpoint.types.voice_message._serialize_json(
            value["voice_message"]
        )
    return out
