"""Generated from Smithy shape ``com.amazonaws.pinpoint#PushNotificationTemplateResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.__string
    import capo_pinpoint.types.android_push_notification_template
    import capo_pinpoint.types.apns_push_notification_template
    import capo_pinpoint.types.default_push_notification_template
    import capo_pinpoint.types.map_of__string
    import capo_pinpoint.types.template_type


class PushNotificationTemplateResponse(TypedDict, closed=True):
    adm: NotRequired[
        "capo_pinpoint.types.android_push_notification_template.AndroidPushNotificationTemplate"
    ]
    """<p>The message template that's used for the ADM (Amazon Device Messaging) channel. This message template overrides the default template for push notification channels (DefaultPushNotificationTemplate).</p>"""
    apns: NotRequired[
        "capo_pinpoint.types.apns_push_notification_template.APNSPushNotificationTemplate"
    ]
    """<p>The message template that's used for the APNs (Apple Push Notification service) channel. This message template overrides the default template for push notification channels (DefaultPushNotificationTemplate).</p>"""
    arn: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The Amazon Resource Name (ARN) of the message template.</p>"""
    baidu: NotRequired[
        "capo_pinpoint.types.android_push_notification_template.AndroidPushNotificationTemplate"
    ]
    """<p>The message template that's used for the Baidu (Baidu Cloud Push) channel. This message template overrides the default template for push notification channels (DefaultPushNotificationTemplate).</p>"""
    creation_date: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The date, in ISO 8601 format, when the message template was created.</p>"""
    default: NotRequired[
        "capo_pinpoint.types.default_push_notification_template.DefaultPushNotificationTemplate"
    ]
    """<p>The default message template that's used for push notification channels.</p>"""
    default_substitutions: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The JSON object that specifies the default values that are used for message variables in the message template. This object is a set of key-value pairs. Each key defines a message variable in the template. The corresponding value defines the default value for that variable.</p>"""
    gcm: NotRequired[
        "capo_pinpoint.types.android_push_notification_template.AndroidPushNotificationTemplate"
    ]
    """<p>The message template that's used for the GCM channel, which is used to send notifications through the Firebase Cloud Messaging (FCM), formerly Google Cloud Messaging (GCM), service. This message template overrides the default template for push notification channels (DefaultPushNotificationTemplate).</p>"""
    last_modified_date: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The date, in ISO 8601 format, when the message template was last modified.</p>"""
    recommender_id: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The unique identifier for the recommender model that's used by the message template.</p>"""
    tags: NotRequired["capo_pinpoint.types.map_of__string.MapOf__string"]
    """<p>A string-to-string map of key-value pairs that identifies the tags that are associated with the message template. Each tag consists of a required tag key and an associated tag value.</p>"""
    template_description: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The custom description of the message template.</p>"""
    template_name: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The name of the message template.</p>"""
    template_type: NotRequired["capo_pinpoint.types.template_type.TemplateType"]
    """<p>The type of channel that the message template is designed for. For a push notification template, this value is PUSH.</p>"""
    version: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The unique identifier, as an integer, for the active version of the message template, or the version of the template that you specified by using the version parameter in your request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PushNotificationTemplateResponse:
    out: PushNotificationTemplateResponse = {}  # type: ignore[typeddict-item]
    if data.get("ADM") is not None:
        import capo_pinpoint.types.android_push_notification_template

        out["adm"] = (
            capo_pinpoint.types.android_push_notification_template._deserialize_json(
                data["ADM"]
            )
        )
    if data.get("APNS") is not None:
        import capo_pinpoint.types.apns_push_notification_template

        out["apns"] = (
            capo_pinpoint.types.apns_push_notification_template._deserialize_json(
                data["APNS"]
            )
        )
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Baidu") is not None:
        import capo_pinpoint.types.android_push_notification_template

        out["baidu"] = (
            capo_pinpoint.types.android_push_notification_template._deserialize_json(
                data["Baidu"]
            )
        )
    if data.get("CreationDate") is not None:
        out["creation_date"] = data["CreationDate"]
    if data.get("Default") is not None:
        import capo_pinpoint.types.default_push_notification_template

        out["default"] = (
            capo_pinpoint.types.default_push_notification_template._deserialize_json(
                data["Default"]
            )
        )
    if data.get("DefaultSubstitutions") is not None:
        out["default_substitutions"] = data["DefaultSubstitutions"]
    if data.get("GCM") is not None:
        import capo_pinpoint.types.android_push_notification_template

        out["gcm"] = (
            capo_pinpoint.types.android_push_notification_template._deserialize_json(
                data["GCM"]
            )
        )
    if data.get("LastModifiedDate") is not None:
        out["last_modified_date"] = data["LastModifiedDate"]
    if data.get("RecommenderId") is not None:
        out["recommender_id"] = data["RecommenderId"]
    if data.get("tags") is not None:
        import capo_pinpoint.types.map_of__string

        out["tags"] = capo_pinpoint.types.map_of__string._deserialize_json(data["tags"])
    if data.get("TemplateDescription") is not None:
        out["template_description"] = data["TemplateDescription"]
    if data.get("TemplateName") is not None:
        out["template_name"] = data["TemplateName"]
    if data.get("TemplateType") is not None:
        import capo_pinpoint.types.template_type

        out["template_type"] = capo_pinpoint.types.template_type._deserialize_json(
            data["TemplateType"]
        )
    if data.get("Version") is not None:
        out["version"] = data["Version"]
    return out
