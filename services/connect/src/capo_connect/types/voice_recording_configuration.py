"""Generated from Smithy shape ``com.amazonaws.connect#VoiceRecordingConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.ivr_recording_track
    import capo_connect.types.voice_recording_track


class VoiceRecordingConfiguration(TypedDict, closed=True):
    voice_recording_track: NotRequired[
        "capo_connect.types.voice_recording_track.VoiceRecordingTrack"
    ]
    """<p>Identifies which track is being recorded.</p>"""
    ivr_recording_track: NotRequired[
        "capo_connect.types.ivr_recording_track.IvrRecordingTrack"
    ]
    """<p>Identifies which IVR track is being recorded.</p> <p>One and only one of the track configurations should be presented in the request.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: VoiceRecordingConfiguration) -> dict:
    out: dict = {}
    if "voice_recording_track" in value:
        import capo_connect.types.voice_recording_track

        out["VoiceRecordingTrack"] = (
            capo_connect.types.voice_recording_track._serialize_json(
                value["voice_recording_track"]
            )
        )
    if "ivr_recording_track" in value:
        import capo_connect.types.ivr_recording_track

        out["IvrRecordingTrack"] = (
            capo_connect.types.ivr_recording_track._serialize_json(
                value["ivr_recording_track"]
            )
        )
    return out
