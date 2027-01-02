"""Generated from Smithy shape ``com.amazonaws.chimesdkvoice#PutVoiceConnectorStreamingConfigurationResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime_sdk_voice.types.streaming_configuration


class PutVoiceConnectorStreamingConfigurationResponse(TypedDict, closed=True):
    streaming_configuration: NotRequired[
        "capo_chime_sdk_voice.types.streaming_configuration.StreamingConfiguration"
    ]
    """<p>The updated streaming settings.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PutVoiceConnectorStreamingConfigurationResponse:
    out: PutVoiceConnectorStreamingConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("StreamingConfiguration") is not None:
        import capo_chime_sdk_voice.types.streaming_configuration

        out["streaming_configuration"] = (
            capo_chime_sdk_voice.types.streaming_configuration._deserialize_json(
                data["StreamingConfiguration"]
            )
        )
    return out


def _redact_sensitive(
    value: PutVoiceConnectorStreamingConfigurationResponse,
) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "streaming_configuration" in value:
        import capo_chime_sdk_voice.types.streaming_configuration

        out["streaming_configuration"] = (
            capo_chime_sdk_voice.types.streaming_configuration._redact_sensitive(
                value["streaming_configuration"]
            )
        )
    return out
