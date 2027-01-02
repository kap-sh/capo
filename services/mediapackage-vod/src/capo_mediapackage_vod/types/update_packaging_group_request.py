"""Generated from Smithy shape ``com.amazonaws.mediapackagevod#UpdatePackagingGroupRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediapackage_vod.types.__string
    import capo_mediapackage_vod.types.authorization


class UpdatePackagingGroupRequest(TypedDict, closed=True):
    authorization: NotRequired[
        "capo_mediapackage_vod.types.authorization.Authorization"
    ]
    id: "capo_mediapackage_vod.types.__string.__string"
    """The ID of a MediaPackage VOD PackagingGroup resource."""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdatePackagingGroupRequest) -> dict:
    out: dict = {}
    if "authorization" in value:
        import capo_mediapackage_vod.types.authorization

        out["authorization"] = (
            capo_mediapackage_vod.types.authorization._serialize_json(
                value["authorization"]
            )
        )
    return out
