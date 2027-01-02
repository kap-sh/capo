"""Generated from Smithy shape ``com.amazonaws.chimesdkmessaging#ChannelMessage``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_messaging.types.channel_message_persistence_type
    import capo_chime_sdk_messaging.types.channel_message_status_structure
    import capo_chime_sdk_messaging.types.channel_message_type
    import capo_chime_sdk_messaging.types.chime_arn
    import capo_chime_sdk_messaging.types.content
    import capo_chime_sdk_messaging.types.content_type
    import capo_chime_sdk_messaging.types.identity
    import capo_chime_sdk_messaging.types.message_attribute_map
    import capo_chime_sdk_messaging.types.message_id
    import capo_chime_sdk_messaging.types.metadata
    import capo_chime_sdk_messaging.types.non_nullable_boolean
    import capo_chime_sdk_messaging.types.sub_channel_id
    import capo_chime_sdk_messaging.types.target_list
    import capo_chime_sdk_messaging.types.timestamp


class ChannelMessage(TypedDict, closed=True):
    channel_arn: NotRequired["capo_chime_sdk_messaging.types.chime_arn.ChimeArn"]
    """<p>The ARN of the channel.</p>"""
    message_id: NotRequired["capo_chime_sdk_messaging.types.message_id.MessageId"]
    """<p>The ID of a message.</p>"""
    content: NotRequired["capo_chime_sdk_messaging.types.content.Content"]
    """<p>The content of the channel message. For Amazon Lex V2 bot responses, this field holds a list of messages originating from the bot. For more information, refer to <a href="https://docs.aws.amazon.com/chime-sdk/latest/dg/appinstance-bots#process-response.html">Processing responses from an AppInstanceBot</a> in the <i>Amazon Chime SDK Messaging Developer Guide</i>.</p>"""
    metadata: NotRequired["capo_chime_sdk_messaging.types.metadata.Metadata"]
    """<p>The message metadata.</p>"""
    type: NotRequired[
        "capo_chime_sdk_messaging.types.channel_message_type.ChannelMessageType"
    ]
    """<p>The message type.</p>"""
    created_timestamp: NotRequired["capo_chime_sdk_messaging.types.timestamp.Timestamp"]
    """<p>The time at which the message was created.</p>"""
    last_edited_timestamp: NotRequired[
        "capo_chime_sdk_messaging.types.timestamp.Timestamp"
    ]
    """<p>The time at which a message was edited.</p>"""
    last_updated_timestamp: NotRequired[
        "capo_chime_sdk_messaging.types.timestamp.Timestamp"
    ]
    """<p>The time at which a message was updated.</p>"""
    sender: NotRequired["capo_chime_sdk_messaging.types.identity.Identity"]
    """<p>The message sender.</p>"""
    redacted: "capo_chime_sdk_messaging.types.non_nullable_boolean.NonNullableBoolean"
    """<p>Hides the content of a message.</p>"""
    persistence: NotRequired[
        "capo_chime_sdk_messaging.types.channel_message_persistence_type.ChannelMessagePersistenceType"
    ]
    """<p>The persistence setting for a channel message.</p>"""
    status: NotRequired[
        "capo_chime_sdk_messaging.types.channel_message_status_structure.ChannelMessageStatusStructure"
    ]
    """<p>The status of the channel message.</p>"""
    message_attributes: NotRequired[
        "capo_chime_sdk_messaging.types.message_attribute_map.MessageAttributeMap"
    ]
    """<p>The attributes for the channel message. For Amazon Lex V2 bot responses, the attributes are mapped to specific fields from the bot. For more information, refer to <a href="https://docs.aws.amazon.com/chime-sdk/latest/dg/appinstance-bots#process-response.html">Processing responses from an AppInstanceBot</a> in the <i>Amazon Chime SDK Messaging Developer Guide</i>.</p>"""
    sub_channel_id: NotRequired[
        "capo_chime_sdk_messaging.types.sub_channel_id.SubChannelId"
    ]
    """<p>The ID of the SubChannel.</p>"""
    content_type: NotRequired["capo_chime_sdk_messaging.types.content_type.ContentType"]
    """<p>The content type of the channel message. For Amazon Lex V2 bot responses, the content type is <code>application/amz-chime-lex-msgs</code> for success responses and <code>application/amz-chime-lex-error</code> for failure responses. For more information, refer to <a href="https://docs.aws.amazon.com/chime-sdk/latest/dg/appinstance-bots#process-response.html">Processing responses from an AppInstanceBot</a> in the <i>Amazon Chime SDK Messaging Developer Guide</i>.</p>"""
    target: NotRequired["capo_chime_sdk_messaging.types.target_list.TargetList"]
    """<p>The target of a message, a sender, a user, or a bot. Only the target and the sender can view targeted messages. Only users who can see targeted messages can take actions on them. However, administrators can delete targeted messages that they can’t see.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ChannelMessage:
    out: ChannelMessage = {}  # type: ignore[typeddict-item]
    if data.get("ChannelArn") is not None:
        out["channel_arn"] = data["ChannelArn"]
    if data.get("MessageId") is not None:
        out["message_id"] = data["MessageId"]
    if data.get("Content") is not None:
        out["content"] = data["Content"]
    if data.get("Metadata") is not None:
        out["metadata"] = data["Metadata"]
    if data.get("Type") is not None:
        import capo_chime_sdk_messaging.types.channel_message_type

        out["type"] = (
            capo_chime_sdk_messaging.types.channel_message_type._deserialize_json(
                data["Type"]
            )
        )
    if data.get("CreatedTimestamp") is not None:
        import capo_chime_sdk_messaging.types.timestamp

        out["created_timestamp"] = (
            capo_chime_sdk_messaging.types.timestamp._deserialize_json(
                data["CreatedTimestamp"]
            )
        )
    if data.get("LastEditedTimestamp") is not None:
        import capo_chime_sdk_messaging.types.timestamp

        out["last_edited_timestamp"] = (
            capo_chime_sdk_messaging.types.timestamp._deserialize_json(
                data["LastEditedTimestamp"]
            )
        )
    if data.get("LastUpdatedTimestamp") is not None:
        import capo_chime_sdk_messaging.types.timestamp

        out["last_updated_timestamp"] = (
            capo_chime_sdk_messaging.types.timestamp._deserialize_json(
                data["LastUpdatedTimestamp"]
            )
        )
    if data.get("Sender") is not None:
        import capo_chime_sdk_messaging.types.identity

        out["sender"] = capo_chime_sdk_messaging.types.identity._deserialize_json(
            data["Sender"]
        )
    if data.get("Redacted") is not None:
        out["redacted"] = data["Redacted"]
    else:
        out["redacted"] = False
    if data.get("Persistence") is not None:
        import capo_chime_sdk_messaging.types.channel_message_persistence_type

        out["persistence"] = (
            capo_chime_sdk_messaging.types.channel_message_persistence_type._deserialize_json(
                data["Persistence"]
            )
        )
    if data.get("Status") is not None:
        import capo_chime_sdk_messaging.types.channel_message_status_structure

        out["status"] = (
            capo_chime_sdk_messaging.types.channel_message_status_structure._deserialize_json(
                data["Status"]
            )
        )
    if data.get("MessageAttributes") is not None:
        import capo_chime_sdk_messaging.types.message_attribute_map

        out["message_attributes"] = (
            capo_chime_sdk_messaging.types.message_attribute_map._deserialize_json(
                data["MessageAttributes"]
            )
        )
    if data.get("SubChannelId") is not None:
        out["sub_channel_id"] = data["SubChannelId"]
    if data.get("ContentType") is not None:
        out["content_type"] = data["ContentType"]
    if data.get("Target") is not None:
        import capo_chime_sdk_messaging.types.target_list

        out["target"] = capo_chime_sdk_messaging.types.target_list._deserialize_json(
            data["Target"]
        )
    return out


def _redact_sensitive(value: ChannelMessage) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "content" in value:
        out["content"] = "*** Sensitive Data Redacted ***"
    if "metadata" in value:
        out["metadata"] = "*** Sensitive Data Redacted ***"
    if "sender" in value:
        import capo_chime_sdk_messaging.types.identity

        out["sender"] = capo_chime_sdk_messaging.types.identity._redact_sensitive(
            value["sender"]
        )
    if "message_attributes" in value:
        out["message_attributes"] = "*** Sensitive Data Redacted ***"
    if "content_type" in value:
        out["content_type"] = "*** Sensitive Data Redacted ***"
    return out
