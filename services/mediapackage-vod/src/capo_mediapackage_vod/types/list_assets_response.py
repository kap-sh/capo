"""Generated from Smithy shape ``com.amazonaws.mediapackagevod#ListAssetsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediapackage_vod.types.__list_of_asset_shallow
    import capo_mediapackage_vod.types.__string


class ListAssetsResponse(TypedDict, closed=True):
    assets: NotRequired[
        "capo_mediapackage_vod.types.__list_of_asset_shallow.__listOfAssetShallow"
    ]
    """A list of MediaPackage VOD Asset resources."""
    next_token: NotRequired["capo_mediapackage_vod.types.__string.__string"]
    """A token that can be used to resume pagination from the end of the collection."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListAssetsResponse:
    out: ListAssetsResponse = {}  # type: ignore[typeddict-item]
    if data.get("assets") is not None:
        import capo_mediapackage_vod.types.__list_of_asset_shallow

        out["assets"] = (
            capo_mediapackage_vod.types.__list_of_asset_shallow._deserialize_json(
                data["assets"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
