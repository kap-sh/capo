"""Generated from Smithy shape ``com.amazonaws.connecthealth#MedicalScribeConfigurationEvent``."""

import json
from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_connecthealth._protocol.eventstream import HeaderValue, Message

if TYPE_CHECKING:
    import capo_connecthealth.types.encounter_context
    import capo_connecthealth.types.medical_scribe_channel_definitions
    import capo_connecthealth.types.medical_scribe_post_stream_action_settings


class MedicalScribeConfigurationEvent(TypedDict, closed=True):
    post_stream_action_settings: "capo_connecthealth.types.medical_scribe_post_stream_action_settings.MedicalScribePostStreamActionSettings"
    """<p>Settings for actions to perform after the stream ends</p>"""
    channel_definitions: NotRequired[
        "capo_connecthealth.types.medical_scribe_channel_definitions.MedicalScribeChannelDefinitions"
    ]
    """<p>Channel definitions for the audio stream</p>"""
    encounter_context: NotRequired[
        "capo_connecthealth.types.encounter_context.EncounterContext"
    ]
    """<p>Context information about the clinical encounter</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: MedicalScribeConfigurationEvent) -> dict:
    out: dict = {}
    import capo_connecthealth.types.medical_scribe_post_stream_action_settings

    out["postStreamActionSettings"] = (
        capo_connecthealth.types.medical_scribe_post_stream_action_settings._serialize_json(
            value["post_stream_action_settings"]
        )
    )
    if "channel_definitions" in value:
        import capo_connecthealth.types.medical_scribe_channel_definitions

        out["channelDefinitions"] = (
            capo_connecthealth.types.medical_scribe_channel_definitions._serialize_json(
                value["channel_definitions"]
            )
        )
    if "encounter_context" in value:
        import capo_connecthealth.types.encounter_context

        out["encounterContext"] = (
            capo_connecthealth.types.encounter_context._serialize_json(
                value["encounter_context"]
            )
        )
    return out


def _serialize_event_json(value: MedicalScribeConfigurationEvent) -> bytes:
    headers: dict[str, HeaderValue] = {
        ":message-type": "event",
        ":event-type": "configurationEvent",
        ":content-type": "application/json",
    }
    payload = b""
    payload = json.dumps(_serialize_json(value)).encode("utf-8")
    return Message(headers=headers, payload=payload).encode()


def _redact_sensitive(value: MedicalScribeConfigurationEvent) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "post_stream_action_settings" in value:
        import capo_connecthealth.types.medical_scribe_post_stream_action_settings

        out["post_stream_action_settings"] = (
            capo_connecthealth.types.medical_scribe_post_stream_action_settings._redact_sensitive(
                value["post_stream_action_settings"]
            )
        )
    if "encounter_context" in value:
        import capo_connecthealth.types.encounter_context

        out["encounter_context"] = (
            capo_connecthealth.types.encounter_context._redact_sensitive(
                value["encounter_context"]
            )
        )
    return out
