"""Generated from Smithy shape ``com.amazonaws.pinpoint#ADMMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.__boolean
    import capo_pinpoint.types.__string
    import capo_pinpoint.types.action
    import capo_pinpoint.types.map_of__string
    import capo_pinpoint.types.map_of_list_of__string


class ADMMessage(TypedDict, closed=True):
    action: NotRequired["capo_pinpoint.types.action.Action"]
    """<p>The action to occur if the recipient taps the push notification. Valid values are:</p> <ul><li><p>OPEN_APP - Your app opens or it becomes the foreground app if it was sent to the background. This is the default action.</p></li> <li><p>DEEP_LINK - Your app opens and displays a designated user interface in the app. This action uses the deep-linking features of the Android platform.</p></li> <li><p>URL - The default mobile browser on the recipient's device opens and loads the web page at a URL that you specify.</p></li></ul>"""
    body: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The body of the notification message.</p>"""
    consolidation_key: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>An arbitrary string that indicates that multiple messages are logically the same and that Amazon Device Messaging (ADM) can drop previously enqueued messages in favor of this message.</p>"""
    data: NotRequired["capo_pinpoint.types.map_of__string.MapOf__string"]
    """<p>The JSON data payload to use for the push notification, if the notification is a silent push notification. This payload is added to the data.pinpoint.jsonBody object of the notification.</p>"""
    expires_after: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The amount of time, in seconds, that ADM should store the message if the recipient's device is offline. Amazon Pinpoint specifies this value in the expiresAfter parameter when it sends the notification message to ADM.</p>"""
    icon_reference: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The icon image name of the asset saved in your app.</p>"""
    image_icon_url: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The URL of the large icon image to display in the content view of the push notification.</p>"""
    image_url: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The URL of an image to display in the push notification.</p>"""
    md5: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The base64-encoded, MD5 checksum of the value specified by the Data property. ADM uses the MD5 value to verify the integrity of the data.</p>"""
    raw_content: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The raw, JSON-formatted string to use as the payload for the notification message. If specified, this value overrides all other content for the message.</p>"""
    silent_push: NotRequired["capo_pinpoint.types.__boolean.__boolean"]
    """<p>Specifies whether the notification is a silent push notification, which is a push notification that doesn't display on a recipient's device. Silent push notifications can be used for cases such as updating an app's configuration or supporting phone home functionality.</p>"""
    small_image_icon_url: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The URL of the small icon image to display in the status bar and the content view of the push notification.</p>"""
    sound: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The sound to play when the recipient receives the push notification. You can use the default stream or specify the file name of a sound resource that's bundled in your app. On an Android platform, the sound file must reside in /res/raw/.</p>"""
    substitutions: NotRequired[
        "capo_pinpoint.types.map_of_list_of__string.MapOfListOf__string"
    ]
    """<p>The default message variables to use in the notification message. You can override the default variables with individual address variables.</p>"""
    title: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The title to display above the notification message on the recipient's device.</p>"""
    url: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The URL to open in the recipient's default mobile browser, if a recipient taps the push notification and the value of the Action property is URL.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ADMMessage) -> dict:
    out: dict = {}
    if "action" in value:
        import capo_pinpoint.types.action

        out["Action"] = capo_pinpoint.types.action._serialize_json(value["action"])
    if "body" in value:
        out["Body"] = value["body"]
    if "consolidation_key" in value:
        out["ConsolidationKey"] = value["consolidation_key"]
    if "data" in value:
        import capo_pinpoint.types.map_of__string

        out["Data"] = capo_pinpoint.types.map_of__string._serialize_json(value["data"])
    if "expires_after" in value:
        out["ExpiresAfter"] = value["expires_after"]
    if "icon_reference" in value:
        out["IconReference"] = value["icon_reference"]
    if "image_icon_url" in value:
        out["ImageIconUrl"] = value["image_icon_url"]
    if "image_url" in value:
        out["ImageUrl"] = value["image_url"]
    if "md5" in value:
        out["MD5"] = value["md5"]
    if "raw_content" in value:
        out["RawContent"] = value["raw_content"]
    if "silent_push" in value:
        out["SilentPush"] = value["silent_push"]
    if "small_image_icon_url" in value:
        out["SmallImageIconUrl"] = value["small_image_icon_url"]
    if "sound" in value:
        out["Sound"] = value["sound"]
    if "substitutions" in value:
        import capo_pinpoint.types.map_of_list_of__string

        out["Substitutions"] = (
            capo_pinpoint.types.map_of_list_of__string._serialize_json(
                value["substitutions"]
            )
        )
    if "title" in value:
        out["Title"] = value["title"]
    if "url" in value:
        out["Url"] = value["url"]
    return out
