"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#GetVoiceConnectorTerminationResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.termination


class GetVoiceConnectorTerminationResponse(TypedDict, closed=True):
    termination: NotRequired["capo_chime_sdk_voice.types.termination.Termination"]
    """<p>The termination setting details.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetVoiceConnectorTerminationResponse:
    out: GetVoiceConnectorTerminationResponse = {}  # type: ignore[typeddict-item]
    if data.get("Termination") is not None:
        import capo_chime_sdk_voice.types.termination

        out["termination"] = capo_chime_sdk_voice.types.termination._deserialize_json(
            data["Termination"]
        )
    return out


def _redact_sensitive(value: GetVoiceConnectorTerminationResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "termination" in value:
        import capo_chime_sdk_voice.types.termination

        out["termination"] = capo_chime_sdk_voice.types.termination._redact_sensitive(
            value["termination"]
        )
    return out
