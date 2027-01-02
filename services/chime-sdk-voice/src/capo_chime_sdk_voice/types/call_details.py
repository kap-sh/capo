"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#CallDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.boolean
    import capo_chime_sdk_voice.types.non_empty_string256
    import capo_chime_sdk_voice.types.voice_connector_id


class CallDetails(TypedDict, closed=True):
    voice_connector_id: NotRequired[
        "capo_chime_sdk_voice.types.voice_connector_id.VoiceConnectorId"
    ]
    """<p>The Voice Connector ID.</p>"""
    transaction_id: NotRequired[
        "capo_chime_sdk_voice.types.non_empty_string256.NonEmptyString256"
    ]
    """<p>The transaction ID of a Voice Connector call.</p>"""
    is_caller: NotRequired["capo_chime_sdk_voice.types.boolean.Boolean"]
    """<p>Identifies a person as the caller or the callee.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CallDetails:
    out: CallDetails = {}  # type: ignore[typeddict-item]
    if data.get("VoiceConnectorId") is not None:
        out["voice_connector_id"] = data["VoiceConnectorId"]
    if data.get("TransactionId") is not None:
        out["transaction_id"] = data["TransactionId"]
    if data.get("IsCaller") is not None:
        out["is_caller"] = data["IsCaller"]
    return out
