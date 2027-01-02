"""Generated from Smithy shape ``com.amazonaws.ivsrealtime#Video``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ivs_realtime.types.bitrate
    import capo_ivs_realtime.types.framerate
    import capo_ivs_realtime.types.height
    import capo_ivs_realtime.types.width


class Video(TypedDict, closed=True):
    width: NotRequired["capo_ivs_realtime.types.width.Width"]
    """<p>Video-resolution width. This must be an even number. Note that the maximum value is determined by <code>width</code> times <code>height</code>, such that the maximum total pixels is 2073600 (1920x1080 or 1080x1920). Default: 1280.</p>"""
    height: NotRequired["capo_ivs_realtime.types.height.Height"]
    """<p>Video-resolution height. This must be an even number. Note that the maximum value is determined by <code>width</code> times <code>height</code>, such that the maximum total pixels is 2073600 (1920x1080 or 1080x1920). Default: 720.</p>"""
    framerate: NotRequired["capo_ivs_realtime.types.framerate.Framerate"]
    """<p>Video frame rate, in fps. Default: 30.</p>"""
    bitrate: NotRequired["capo_ivs_realtime.types.bitrate.Bitrate"]
    """<p>Bitrate for generated output, in bps. Default: 2500000.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Video) -> dict:
    out: dict = {}
    if "width" in value:
        out["width"] = value["width"]
    if "height" in value:
        out["height"] = value["height"]
    if "framerate" in value:
        out["framerate"] = (
            "NaN"
            if value["framerate"] != value["framerate"]
            else "Infinity"
            if value["framerate"] == float("inf")
            else "-Infinity"
            if value["framerate"] == float("-inf")
            else value["framerate"]
        )
    if "bitrate" in value:
        out["bitrate"] = value["bitrate"]
    return out


def _deserialize_json(data: dict) -> Video:
    out: Video = {}  # type: ignore[typeddict-item]
    if data.get("width") is not None:
        out["width"] = data["width"]
    if data.get("height") is not None:
        out["height"] = data["height"]
    if data.get("framerate") is not None:
        out["framerate"] = float(data["framerate"])
    if data.get("bitrate") is not None:
        out["bitrate"] = data["bitrate"]
    return out
