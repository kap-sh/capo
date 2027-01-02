"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#VoiceConnectorGroup``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.call_distribution_type
    import capo_chime_sdk_voice.types.iso8601_timestamp
    import capo_chime_sdk_voice.types.non_empty_string
    import capo_chime_sdk_voice.types.voice_connector_group_name
    import capo_chime_sdk_voice.types.voice_connector_item_list


class VoiceConnectorGroup(TypedDict, closed=True):
    voice_connector_group_id: NotRequired[
        "capo_chime_sdk_voice.types.non_empty_string.NonEmptyString"
    ]
    """<p>The ID of a Voice Connector group.</p>"""
    name: NotRequired[
        "capo_chime_sdk_voice.types.voice_connector_group_name.VoiceConnectorGroupName"
    ]
    """<p>The name of a Voice Connector group.</p>"""
    voice_connector_items: NotRequired[
        "capo_chime_sdk_voice.types.voice_connector_item_list.VoiceConnectorItemList"
    ]
    """<p>The Voice Connectors to which you route inbound calls.</p>"""
    created_timestamp: NotRequired[
        "capo_chime_sdk_voice.types.iso8601_timestamp.Iso8601Timestamp"
    ]
    """<p>The Voice Connector group's creation time stamp, in ISO 8601 format.</p>"""
    updated_timestamp: NotRequired[
        "capo_chime_sdk_voice.types.iso8601_timestamp.Iso8601Timestamp"
    ]
    """<p>The Voice Connector group's creation time stamp, in ISO 8601 format.</p>"""
    voice_connector_group_arn: NotRequired[
        "capo_chime_sdk_voice.types.non_empty_string.NonEmptyString"
    ]
    """<p>The ARN of the Voice Connector group.</p>"""
    call_distribution_type: NotRequired[
        "capo_chime_sdk_voice.types.call_distribution_type.CallDistributionType"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> VoiceConnectorGroup:
    out: VoiceConnectorGroup = {}  # type: ignore[typeddict-item]
    if data.get("VoiceConnectorGroupId") is not None:
        out["voice_connector_group_id"] = data["VoiceConnectorGroupId"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("VoiceConnectorItems") is not None:
        import capo_chime_sdk_voice.types.voice_connector_item_list

        out["voice_connector_items"] = (
            capo_chime_sdk_voice.types.voice_connector_item_list._deserialize_json(
                data["VoiceConnectorItems"]
            )
        )
    if data.get("CreatedTimestamp") is not None:
        import capo_chime_sdk_voice.types.iso8601_timestamp

        out["created_timestamp"] = (
            capo_chime_sdk_voice.types.iso8601_timestamp._deserialize_json(
                data["CreatedTimestamp"]
            )
        )
    if data.get("UpdatedTimestamp") is not None:
        import capo_chime_sdk_voice.types.iso8601_timestamp

        out["updated_timestamp"] = (
            capo_chime_sdk_voice.types.iso8601_timestamp._deserialize_json(
                data["UpdatedTimestamp"]
            )
        )
    if data.get("VoiceConnectorGroupArn") is not None:
        out["voice_connector_group_arn"] = data["VoiceConnectorGroupArn"]
    if data.get("CallDistributionType") is not None:
        import capo_chime_sdk_voice.types.call_distribution_type

        out["call_distribution_type"] = (
            capo_chime_sdk_voice.types.call_distribution_type._deserialize_json(
                data["CallDistributionType"]
            )
        )
    return out
