"""Generated from Smithy shape ``com.amazonaws.mediapackagevod#DeletePackagingGroupRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_mediapackage_vod.types.__string


class DeletePackagingGroupRequest(TypedDict, closed=True):
    id: "capo_mediapackage_vod.types.__string.__string"
    """The ID of the MediaPackage VOD PackagingGroup resource to delete."""


# --- restJson1 ser/de ---
def _serialize_json(value: DeletePackagingGroupRequest) -> dict:
    out: dict = {}
    return out
