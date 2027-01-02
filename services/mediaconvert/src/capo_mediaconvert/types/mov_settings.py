"""Generated from Smithy shape ``com.amazonaws.mediaconvert#MovSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconvert.types.cmfc_audio_duration
    import capo_mediaconvert.types.mov_clap_atom
    import capo_mediaconvert.types.mov_cslg_atom
    import capo_mediaconvert.types.mov_mpeg2_four_cc_control
    import capo_mediaconvert.types.mov_padding_control
    import capo_mediaconvert.types.mov_reference


class MovSettings(TypedDict, closed=True):
    audio_duration: NotRequired[
        "capo_mediaconvert.types.cmfc_audio_duration.CmfcAudioDuration"
    ]
    """Specify this setting only when your output will be consumed by a downstream repackaging workflow that is sensitive to very small duration differences between video and audio. For this situation, choose Match video duration. In all other cases, keep the default value, Default codec duration. When you choose Match video duration, MediaConvert pads the output audio streams with silence or trims them to ensure that the total duration of each audio stream is at least as long as the total duration of the video stream. After padding or trimming, the audio stream duration is no more than one frame longer than the video stream. MediaConvert applies audio padding or trimming only to the end of the last segment of the output. For unsegmented outputs, MediaConvert adds padding only to the end of the file. When you keep the default value, any minor discrepancies between audio and video duration will depend on your output audio codec."""
    clap_atom: NotRequired["capo_mediaconvert.types.mov_clap_atom.MovClapAtom"]
    """When enabled, include 'clap' atom if appropriate for the video output settings."""
    cslg_atom: NotRequired["capo_mediaconvert.types.mov_cslg_atom.MovCslgAtom"]
    """When enabled, file composition times will start at zero, composition times in the 'ctts' (composition time to sample) box for B-frames will be negative, and a 'cslg' (composition shift least greatest) box will be included per 14496-1 amendment 1. This improves compatibility with Apple players and tools."""
    mpeg2_four_cc_control: NotRequired[
        "capo_mediaconvert.types.mov_mpeg2_four_cc_control.MovMpeg2FourCCControl"
    ]
    """When set to XDCAM, writes MPEG2 video streams into the QuickTime file using XDCAM fourcc codes. This increases compatibility with Apple editors and players, but may decrease compatibility with other players. Only applicable when the video codec is MPEG2."""
    padding_control: NotRequired[
        "capo_mediaconvert.types.mov_padding_control.MovPaddingControl"
    ]
    """Unless you need Omneon compatibility: Keep the default value, None. To make this output compatible with Omneon: Choose Omneon. When you do, MediaConvert increases the length of the 'elst' edit list atom. Note that this might cause file rejections when a recipient of the output file doesn't expect this extra padding."""
    reference: NotRequired["capo_mediaconvert.types.mov_reference.MovReference"]
    """Always keep the default value (SELF_CONTAINED) for this setting."""


# --- restJson1 ser/de ---
def _serialize_json(value: MovSettings) -> dict:
    out: dict = {}
    if "audio_duration" in value:
        import capo_mediaconvert.types.cmfc_audio_duration

        out["audioDuration"] = (
            capo_mediaconvert.types.cmfc_audio_duration._serialize_json(
                value["audio_duration"]
            )
        )
    if "clap_atom" in value:
        import capo_mediaconvert.types.mov_clap_atom

        out["clapAtom"] = capo_mediaconvert.types.mov_clap_atom._serialize_json(
            value["clap_atom"]
        )
    if "cslg_atom" in value:
        import capo_mediaconvert.types.mov_cslg_atom

        out["cslgAtom"] = capo_mediaconvert.types.mov_cslg_atom._serialize_json(
            value["cslg_atom"]
        )
    if "mpeg2_four_cc_control" in value:
        import capo_mediaconvert.types.mov_mpeg2_four_cc_control

        out["mpeg2FourCCControl"] = (
            capo_mediaconvert.types.mov_mpeg2_four_cc_control._serialize_json(
                value["mpeg2_four_cc_control"]
            )
        )
    if "padding_control" in value:
        import capo_mediaconvert.types.mov_padding_control

        out["paddingControl"] = (
            capo_mediaconvert.types.mov_padding_control._serialize_json(
                value["padding_control"]
            )
        )
    if "reference" in value:
        import capo_mediaconvert.types.mov_reference

        out["reference"] = capo_mediaconvert.types.mov_reference._serialize_json(
            value["reference"]
        )
    return out


def _deserialize_json(data: dict) -> MovSettings:
    out: MovSettings = {}  # type: ignore[typeddict-item]
    if data.get("audioDuration") is not None:
        import capo_mediaconvert.types.cmfc_audio_duration

        out["audio_duration"] = (
            capo_mediaconvert.types.cmfc_audio_duration._deserialize_json(
                data["audioDuration"]
            )
        )
    if data.get("clapAtom") is not None:
        import capo_mediaconvert.types.mov_clap_atom

        out["clap_atom"] = capo_mediaconvert.types.mov_clap_atom._deserialize_json(
            data["clapAtom"]
        )
    if data.get("cslgAtom") is not None:
        import capo_mediaconvert.types.mov_cslg_atom

        out["cslg_atom"] = capo_mediaconvert.types.mov_cslg_atom._deserialize_json(
            data["cslgAtom"]
        )
    if data.get("mpeg2FourCCControl") is not None:
        import capo_mediaconvert.types.mov_mpeg2_four_cc_control

        out["mpeg2_four_cc_control"] = (
            capo_mediaconvert.types.mov_mpeg2_four_cc_control._deserialize_json(
                data["mpeg2FourCCControl"]
            )
        )
    if data.get("paddingControl") is not None:
        import capo_mediaconvert.types.mov_padding_control

        out["padding_control"] = (
            capo_mediaconvert.types.mov_padding_control._deserialize_json(
                data["paddingControl"]
            )
        )
    if data.get("reference") is not None:
        import capo_mediaconvert.types.mov_reference

        out["reference"] = capo_mediaconvert.types.mov_reference._deserialize_json(
            data["reference"]
        )
    return out
