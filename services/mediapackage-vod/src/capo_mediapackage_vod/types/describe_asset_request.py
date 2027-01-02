"""Generated from Smithy shape ``com.amazonaws.mediapackagevod#DescribeAssetRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_mediapackage_vod.types.__string


class DescribeAssetRequest(TypedDict, closed=True):
    id: "capo_mediapackage_vod.types.__string.__string"
    """The ID of an MediaPackage VOD Asset resource."""


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeAssetRequest) -> dict:
    out: dict = {}
    return out
