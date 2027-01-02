"""Generated from Smithy shape ``com.amazonaws.mediaconnect#Fmtp``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.colorimetry
    import capo_mediaconnect.types.range
    import capo_mediaconnect.types.scan_mode
    import capo_mediaconnect.types.tcs


class Fmtp(TypedDict, closed=True):
    channel_order: NotRequired["str"]
    """<p> The format of the audio channel. </p>"""
    colorimetry: NotRequired["capo_mediaconnect.types.colorimetry.Colorimetry"]
    """<p>The format used for the representation of color. </p>"""
    exact_framerate: NotRequired["str"]
    """<p>The frame rate for the video stream, in frames/second. For example: 60000/1001. </p>"""
    par: NotRequired["str"]
    """<p>The pixel aspect ratio (PAR) of the video. </p>"""
    range: NotRequired["capo_mediaconnect.types.range.Range"]
    """<p>The encoding range of the video. </p>"""
    scan_mode: NotRequired["capo_mediaconnect.types.scan_mode.ScanMode"]
    """<p>The type of compression that was used to smooth the video’s appearance. </p>"""
    tcs: NotRequired["capo_mediaconnect.types.tcs.Tcs"]
    """<p>The transfer characteristic system (TCS) that is used in the video. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Fmtp:
    out: Fmtp = {}  # type: ignore[typeddict-item]
    if data.get("channelOrder") is not None:
        out["channel_order"] = data["channelOrder"]
    if data.get("colorimetry") is not None:
        import capo_mediaconnect.types.colorimetry

        out["colorimetry"] = capo_mediaconnect.types.colorimetry._deserialize_json(
            data["colorimetry"]
        )
    if data.get("exactFramerate") is not None:
        out["exact_framerate"] = data["exactFramerate"]
    if data.get("par") is not None:
        out["par"] = data["par"]
    if data.get("range") is not None:
        import capo_mediaconnect.types.range

        out["range"] = capo_mediaconnect.types.range._deserialize_json(data["range"])
    if data.get("scanMode") is not None:
        import capo_mediaconnect.types.scan_mode

        out["scan_mode"] = capo_mediaconnect.types.scan_mode._deserialize_json(
            data["scanMode"]
        )
    if data.get("tcs") is not None:
        import capo_mediaconnect.types.tcs

        out["tcs"] = capo_mediaconnect.types.tcs._deserialize_json(data["tcs"])
    return out
