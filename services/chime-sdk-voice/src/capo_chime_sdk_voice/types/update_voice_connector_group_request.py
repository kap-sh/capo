"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#UpdateVoiceConnectorGroupRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.call_distribution_type
    import capo_chime_sdk_voice.types.non_empty_string
    import capo_chime_sdk_voice.types.voice_connector_group_name
    import capo_chime_sdk_voice.types.voice_connector_item_list


class UpdateVoiceConnectorGroupRequest(TypedDict, closed=True):
    voice_connector_group_id: (
        "capo_chime_sdk_voice.types.non_empty_string.NonEmptyString"
    )
    """<p>The Voice Connector ID.</p>"""
    name: (
        "capo_chime_sdk_voice.types.voice_connector_group_name.VoiceConnectorGroupName"
    )
    """<p>The name of the Voice Connector group.</p>"""
    voice_connector_items: (
        "capo_chime_sdk_voice.types.voice_connector_item_list.VoiceConnectorItemList"
    )
    """<p>The <code>VoiceConnectorItems</code> to associate with the Voice Connector group.</p>"""
    call_distribution_type: NotRequired[
        "capo_chime_sdk_voice.types.call_distribution_type.CallDistributionType"
    ]


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateVoiceConnectorGroupRequest) -> dict:
    out: dict = {}
    out["Name"] = value["name"]
    import capo_chime_sdk_voice.types.voice_connector_item_list

    out["VoiceConnectorItems"] = (
        capo_chime_sdk_voice.types.voice_connector_item_list._serialize_json(
            value["voice_connector_items"]
        )
    )
    if "call_distribution_type" in value:
        import capo_chime_sdk_voice.types.call_distribution_type

        out["CallDistributionType"] = (
            capo_chime_sdk_voice.types.call_distribution_type._serialize_json(
                value["call_distribution_type"]
            )
        )
    return out
