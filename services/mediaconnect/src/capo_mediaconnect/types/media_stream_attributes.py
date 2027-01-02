"""Generated from Smithy shape ``com.amazonaws.mediaconnect#MediaStreamAttributes``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.fmtp


class MediaStreamAttributes(TypedDict, closed=True):
    fmtp: NotRequired["capo_mediaconnect.types.fmtp.Fmtp"]
    """<p>The settings that you want to use to define the media stream. </p>"""
    lang: NotRequired["str"]
    """<p>The audio language, in a format that is recognized by the receiver. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MediaStreamAttributes:
    out: MediaStreamAttributes = {}  # type: ignore[typeddict-item]
    if data.get("fmtp") is not None:
        import capo_mediaconnect.types.fmtp

        out["fmtp"] = capo_mediaconnect.types.fmtp._deserialize_json(data["fmtp"])
    if data.get("lang") is not None:
        out["lang"] = data["lang"]
    return out
