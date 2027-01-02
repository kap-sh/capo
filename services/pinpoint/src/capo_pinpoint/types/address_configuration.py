"""Generated from Smithy shape ``com.amazonaws.pinpoint#AddressConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.__string
    import capo_pinpoint.types.channel_type
    import capo_pinpoint.types.map_of__string
    import capo_pinpoint.types.map_of_list_of__string


class AddressConfiguration(TypedDict, closed=True):
    body_override: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The message body to use instead of the default message body. This value overrides the default message body.</p>"""
    channel_type: NotRequired["capo_pinpoint.types.channel_type.ChannelType"]
    """<p>The channel to use when sending the message.</p>"""
    context: NotRequired["capo_pinpoint.types.map_of__string.MapOf__string"]
    """<p>An object that maps custom attributes to attributes for the address and is attached to the message. Attribute names are case sensitive.</p> <p>For a push notification, this payload is added to the data.pinpoint object. For an email or text message, this payload is added to email/SMS delivery receipt event attributes.</p>"""
    raw_content: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The raw, JSON-formatted string to use as the payload for the message. If specified, this value overrides all other values for the message.</p>"""
    substitutions: NotRequired[
        "capo_pinpoint.types.map_of_list_of__string.MapOfListOf__string"
    ]
    """<p>A map of the message variables to merge with the variables specified by properties of the DefaultMessage object. The variables specified in this map take precedence over all other variables.</p>"""
    title_override: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The message title to use instead of the default message title. This value overrides the default message title.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AddressConfiguration) -> dict:
    out: dict = {}
    if "body_override" in value:
        out["BodyOverride"] = value["body_override"]
    if "channel_type" in value:
        import capo_pinpoint.types.channel_type

        out["ChannelType"] = capo_pinpoint.types.channel_type._serialize_json(
            value["channel_type"]
        )
    if "context" in value:
        import capo_pinpoint.types.map_of__string

        out["Context"] = capo_pinpoint.types.map_of__string._serialize_json(
            value["context"]
        )
    if "raw_content" in value:
        out["RawContent"] = value["raw_content"]
    if "substitutions" in value:
        import capo_pinpoint.types.map_of_list_of__string

        out["Substitutions"] = (
            capo_pinpoint.types.map_of_list_of__string._serialize_json(
                value["substitutions"]
            )
        )
    if "title_override" in value:
        out["TitleOverride"] = value["title_override"]
    return out
