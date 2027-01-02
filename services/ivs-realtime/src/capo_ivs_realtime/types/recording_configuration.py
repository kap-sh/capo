"""Generated from Smithy shape ``com.amazonaws.ivsrealtime#RecordingConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ivs_realtime.types.composition_recording_hls_configuration
    import capo_ivs_realtime.types.recording_configuration_format


class RecordingConfiguration(TypedDict, closed=True):
    hls_configuration: NotRequired[
        "capo_ivs_realtime.types.composition_recording_hls_configuration.CompositionRecordingHlsConfiguration"
    ]
    """<p>An HLS configuration object to return information about how the recording will be configured.</p>"""
    format: NotRequired[
        "capo_ivs_realtime.types.recording_configuration_format.RecordingConfigurationFormat"
    ]
    """<p>The recording format for storing a recording in Amazon S3.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RecordingConfiguration) -> dict:
    out: dict = {}
    if "hls_configuration" in value:
        import capo_ivs_realtime.types.composition_recording_hls_configuration

        out["hlsConfiguration"] = (
            capo_ivs_realtime.types.composition_recording_hls_configuration._serialize_json(
                value["hls_configuration"]
            )
        )
    if "format" in value:
        out["format"] = value["format"]
    return out


def _deserialize_json(data: dict) -> RecordingConfiguration:
    out: RecordingConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("hlsConfiguration") is not None:
        import capo_ivs_realtime.types.composition_recording_hls_configuration

        out["hls_configuration"] = (
            capo_ivs_realtime.types.composition_recording_hls_configuration._deserialize_json(
                data["hlsConfiguration"]
            )
        )
    if data.get("format") is not None:
        out["format"] = data["format"]
    return out
