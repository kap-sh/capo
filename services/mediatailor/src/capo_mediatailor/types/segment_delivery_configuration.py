"""Generated from Smithy shape ``com.amazonaws.mediatailor#SegmentDeliveryConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediatailor.types.__string


class SegmentDeliveryConfiguration(TypedDict, closed=True):
    base_url: NotRequired["capo_mediatailor.types.__string.__string"]
    """<p>The base URL of the host or path of the segment delivery server that you're using to serve segments. This is typically a content delivery network (CDN). The URL can be absolute or relative. To use an absolute URL include the protocol, such as <code>https://example.com/some/path</code>. To use a relative URL specify the relative path, such as <code>/some/path*</code>.</p>"""
    name: NotRequired["capo_mediatailor.types.__string.__string"]
    """<p>A unique identifier used to distinguish between multiple segment delivery configurations in a source location.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SegmentDeliveryConfiguration) -> dict:
    out: dict = {}
    if "base_url" in value:
        out["BaseUrl"] = value["base_url"]
    if "name" in value:
        out["Name"] = value["name"]
    return out


def _deserialize_json(data: dict) -> SegmentDeliveryConfiguration:
    out: SegmentDeliveryConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("BaseUrl") is not None:
        out["base_url"] = data["BaseUrl"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    return out
