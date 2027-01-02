"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#GetVoiceConnectorTerminationHealthResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.termination_health


class GetVoiceConnectorTerminationHealthResponse(TypedDict, closed=True):
    termination_health: NotRequired[
        "capo_chime_sdk_voice.types.termination_health.TerminationHealth"
    ]
    """<p>The termination health details.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetVoiceConnectorTerminationHealthResponse:
    out: GetVoiceConnectorTerminationHealthResponse = {}  # type: ignore[typeddict-item]
    if data.get("TerminationHealth") is not None:
        import capo_chime_sdk_voice.types.termination_health

        out["termination_health"] = (
            capo_chime_sdk_voice.types.termination_health._deserialize_json(
                data["TerminationHealth"]
            )
        )
    return out
