"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#PutVoiceConnectorTerminationCredentialsRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.credential_list
    import capo_chime_sdk_voice.types.voice_connector_id


class PutVoiceConnectorTerminationCredentialsRequest(TypedDict, closed=True):
    voice_connector_id: "capo_chime_sdk_voice.types.voice_connector_id.VoiceConnectorId"
    """<p>The Voice Connector ID.</p>"""
    credentials: NotRequired[
        "capo_chime_sdk_voice.types.credential_list.CredentialList"
    ]
    """<p>The termination credentials being updated.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PutVoiceConnectorTerminationCredentialsRequest) -> dict:
    out: dict = {}
    if "credentials" in value:
        import capo_chime_sdk_voice.types.credential_list

        out["Credentials"] = capo_chime_sdk_voice.types.credential_list._serialize_json(
            value["credentials"]
        )
    return out


def _redact_sensitive(
    value: PutVoiceConnectorTerminationCredentialsRequest,
) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "credentials" in value:
        import capo_chime_sdk_voice.types.credential_list

        out["credentials"] = (
            capo_chime_sdk_voice.types.credential_list._redact_sensitive(
                value["credentials"]
            )
        )
    return out
