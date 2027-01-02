"""Generated from Smithy shape ``com.amazonaws.mediaconnect#FmtpRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.colorimetry
    import capo_mediaconnect.types.range
    import capo_mediaconnect.types.scan_mode
    import capo_mediaconnect.types.tcs


class FmtpRequest(TypedDict, closed=True):
    channel_order: NotRequired["str"]
    """<p> The format of the audio channel.</p>"""
    colorimetry: NotRequired["capo_mediaconnect.types.colorimetry.Colorimetry"]
    """<p> The format that is used for the representation of color.</p>"""
    exact_framerate: NotRequired["str"]
    """<p> The frame rate for the video stream, in frames/second. For example: 60000/1001. If you specify a whole number, MediaConnect uses a ratio of N/1. For example, if you specify 60, MediaConnect uses 60/1 as the <code>exactFramerate</code>.</p>"""
    par: NotRequired["str"]
    """<p> The pixel aspect ratio (PAR) of the video.</p>"""
    range: NotRequired["capo_mediaconnect.types.range.Range"]
    """<p> The encoding range of the video.</p>"""
    scan_mode: NotRequired["capo_mediaconnect.types.scan_mode.ScanMode"]
    """<p> The type of compression that was used to smooth the video’s appearance.</p>"""
    tcs: NotRequired["capo_mediaconnect.types.tcs.Tcs"]
    """<p> The transfer characteristic system (TCS) that is used in the video.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: FmtpRequest) -> dict:
    out: dict = {}
    if "channel_order" in value:
        out["channelOrder"] = value["channel_order"]
    if "colorimetry" in value:
        import capo_mediaconnect.types.colorimetry

        out["colorimetry"] = capo_mediaconnect.types.colorimetry._serialize_json(
            value["colorimetry"]
        )
    if "exact_framerate" in value:
        out["exactFramerate"] = value["exact_framerate"]
    if "par" in value:
        out["par"] = value["par"]
    if "range" in value:
        import capo_mediaconnect.types.range

        out["range"] = capo_mediaconnect.types.range._serialize_json(value["range"])
    if "scan_mode" in value:
        import capo_mediaconnect.types.scan_mode

        out["scanMode"] = capo_mediaconnect.types.scan_mode._serialize_json(
            value["scan_mode"]
        )
    if "tcs" in value:
        import capo_mediaconnect.types.tcs

        out["tcs"] = capo_mediaconnect.types.tcs._serialize_json(value["tcs"])
    return out
