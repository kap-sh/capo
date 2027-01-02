"""Generated from Smithy shape ``com.amazonaws.mediatailor#DescribeVodSourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_mediatailor.types.__string


class DescribeVodSourceRequest(TypedDict, closed=True):
    source_location_name: "capo_mediatailor.types.__string.__string"
    """<p>The name of the source location associated with this VOD Source.</p>"""
    vod_source_name: "capo_mediatailor.types.__string.__string"
    """<p>The name of the VOD Source.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeVodSourceRequest) -> dict:
    out: dict = {}
    return out
